"""Run paired headless career trials through goal2's season worker."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sys

from goal2.core.views import Memory, player_card
from goal2.engine.original_match.image import Image
from goal2.game import engine_tables, native_new_game, rust_match
from goal2.game.live_marking import live_marking_targets
from goal2.game.prematch_view import PrematchView
from goal2.game.season_worker import SeasonWorker


MATCH_EDITS = ("tactics", "positions", "own_tactics", "marking")
PROFILE_FIELDS = {*MATCH_EDITS, "squad", "swaps", "mark_forward", "formation"}
LEFT = (3, 7, 10)
RIGHT = (4, 8, 11)
LINES = (0, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 3, 3)


def wrong_foot(word, record, post):
    # goal2-archaeology F028, section 7. The right flank checks even two-footed players.
    club = record[7]
    left_foot = club not in RIGHT if word % 3 == 1 else club in LEFT
    two_footed = record[5] + record[2] == 30
    return (post in LEFT and not left_foot and not two_footed) or (post in RIGHT and left_foot)


def natural_pool_xi(view, image, formation):
    """Pick each post from eligible club-position matches in the squad and pool."""
    candidates = (*view.squad, *view.pool)
    selected = set()
    for post, count in Counter(formation).items():
        eligible = [
            word for word in candidates if view.available(word) and view.record(word)[7] == post
            and not wrong_foot(word, view.record(word), post)
        ]
        if len(eligible) < count:
            raise ValueError(f"need {count} eligible natural players at position {post}, found {len(eligible)}")

        def rank(word):
            card = player_card(image, word)
            skills = dict(card["skills"])
            rating = skills["keeping"] + skills["kicking"] if post == 0 else sum(
                value for skill, value in skills.items() if skill != "keeping"
            )
            energy = view.record(word)[14]
            return rating, energy, -word

        selected.update(sorted(eligible, key=rank, reverse=True)[:count])
    return selected


def formation_edits(view, formation):
    """Assign the existing XI to posts, preserving natural roles and avoiding wrong-footed flanks."""
    players = view.eleven
    costs = []
    for word in players:
        record = view.record(word)
        current, club = record[6:8]
        costs.append([
            10_000 * ((club == 0) != (post == 0))
            + 1_000 * wrong_foot(word, record, post)
            + 10 * abs(LINES[club] - LINES[post]) + 3 * (club != post) + (current != post)
            for post in formation
        ])

    @lru_cache(maxsize=None)
    def assign(used):
        index = used.bit_count()
        if index == len(players):
            return 0, ()
        best = (float("inf"), ())
        for slot, cost in enumerate(costs[index]):
            bit = 1 << slot
            if not used & bit:
                total, rest = assign(used | bit)
                best = min(best, (cost + total, (slot, *rest)))
        return best

    _, slots = assign(0)
    return {str(word): formation[slot] for word, slot in zip(players, slots) if view.record(word)[6] != formation[slot]}


class Arena:
    def __init__(self, state, country):
        self.worker = SeasonWorker()
        self.number = 0
        self.country = country
        image = Image.from_state(state, engine_tables.load())
        if image.managed_countries() != [country]:
            raise ValueError(f"expected only country {country} managed, found {image.managed_countries()}")
        self.names = Memory(image)
        self.send("open", state=state)

    def send(self, action, **fields):
        self.number += 1
        return self.worker.dispatch(dict(op="season", action=action, request=self.number, **fields))

    def pending(self):
        for _ in range(30):
            match = self.worker.session.pending_match
            if match is not None:
                if match.side is None or match.opts["managed"] != self.country:
                    raise RuntimeError("the worker handed off a match without the requested manager")
                self.send("configure", post_match_review=True)
                return match
            self.send("press")
        raise RuntimeError("no managed fixture reached within 30 Play actions")

    def snapshot(self, decision, data):
        packet = self.send("preview", decision=decision)
        return PrematchView.from_preview(packet, data, decision=decision, managed_country=self.country)

    def eligibility_swaps(self, view):
        reserves = [word for word in (*view.bench, *view.pool) if view.available(word)]
        swaps = []
        for starter in view.eleven:
            if view.available(starter):
                continue
            position = view.record(starter)[6]
            replacement = next((word for word in reserves if view.record(word)[6] == position), None)
            if replacement is None:
                raise ValueError(f"no eligible same-position replacement for starter {starter}")
            reserves.remove(replacement)
            swaps.append([starter, replacement])
        return swaps

    def play(self, profile, *, first_match):
        match = self.pending()
        kickoff = None
        applied = {}
        selected = None
        squad_checked = eligibility_checked = formation_checked = tactics_checked = False
        for _ in range(4000):
            reply = self.send("next", count=32)
            if (decision := reply["decision"]) is not None:
                data = reply["events"][-1]["data"]
                context = data["context"]
                answer = {}
                if context == "pre_match":
                    if data.get("refused"):
                        raise ValueError(f"team selection refused: {data['refused']}")
                    if not squad_checked:
                        squad_checked = True
                        swaps = profile.get("swaps", []) if first_match else []
                        if profile.get("squad") == "natural-pool":
                            packet = self.send("preview", decision=decision)
                            view = PrematchView.from_preview(packet, data, decision=decision, managed_country=self.country)
                            image = Image.from_state(packet["state"], engine_tables.load())
                            selected = natural_pool_xi(view, image, profile["formation"])
                            outgoing = [word for word in view.eleven if word not in selected]
                            incoming = sorted(selected.difference(view.eleven))
                            swaps = list(map(list, zip(outgoing, incoming, strict=True)))
                            applied["pool_promotions"] = [word for word in incoming if word in view.pool]
                        if swaps:
                            self.send("answer", decision=decision, answer={"edit_only": True, "substitutions": swaps})
                            applied["swaps"] = swaps
                            continue
                    if not eligibility_checked:
                        eligibility_checked = True
                        swaps = self.eligibility_swaps(self.snapshot(decision, data))
                        if swaps:
                            self.send("answer", decision=decision, answer={"edit_only": True, "substitutions": swaps})
                            applied["eligibility_swaps"] = swaps
                            continue
                    if not formation_checked:
                        formation_checked = True
                        if formation := profile.get("formation"):
                            edits = formation_edits(self.snapshot(decision, data), formation)
                            if edits:
                                self.send("answer", decision=decision, answer={"edit_only": True, "positions": edits})
                                applied["positions"] = edits
                                continue
                    if not tactics_checked:
                        tactics_checked = True
                        answer = {key: profile[key] for key in MATCH_EDITS if profile.get(key)}
                        if profile.get("mark_forward"):
                            view = self.snapshot(decision, data)
                            marker = next((w for w in view.eleven if view.available(w) and view.record(w)[6] in (2, 3, 4)
                                           and view.can_mark(w)), None)
                            targets = live_marking_targets(marker, view.eleven, view.opponents, view.players, view.setup)
                            forward = next((w for w in targets if w and view.record(w)[6] in (12, 13)), None)
                            if forward is None:
                                raise ValueError("no available defender and opposing forward for man marking")
                            answer["marking"] = {**answer.get("marking", {}), str(marker): forward}
                        if answer:
                            self.send("answer", decision=decision, answer={"edit_only": True, **answer})
                            applied.update(answer)
                            continue
                    posts = dict(data["positions"])
                    shape = [posts[word] for word in data["eleven"] if word]
                    kickoff = {"eleven": data["eleven"], "tactics": data["tactics"], "posts": shape}
                    if profile.get("formation") and sorted(shape) != sorted(profile["formation"]):
                        raise ValueError(f"formation was not applied: confirmed posts are {shape}")
                    if selected is not None:
                        view = self.snapshot(decision, data)
                        if set(view.eleven) != selected or any(
                            view.record(word)[7] != posts[word] or wrong_foot(word, view.record(word), posts[word])
                            for word in view.eleven
                        ):
                            raise ValueError("the natural pool XI or its positions were not applied")
                    if applied.get("marking"):
                        view = self.snapshot(decision, data)
                        for word, target in applied["marking"].items():
                            if view.marking_goal(int(word)) != target:
                                raise ValueError(f"marking assignment for {word} was not applied")
                    for kind in ("swaps", "eligibility_swaps"):
                        if any(on not in data["eleven"] + data["bench"] for _, on in applied.get(kind, [])):
                            raise ValueError(f"an incoming player from {kind} did not reach the squad")
                    if profile.get("tactics"):
                        for bit, enabled in profile["tactics"].items():
                            if bool(data["tactics"] & (1 << (int(bit) - 1))) != enabled:
                                raise ValueError(f"team tactic {bit} was not applied")
                elif context == "post_match":
                    answer = {"post_match_exit": True}
                elif context == "substitution_opportunity":
                    answer = {"opportunity": "timeout"}
                elif context == "set_piece":
                    answer = {"taker": None}
                self.send("answer", decision=decision, answer=answer)
            if reply["exhausted"]:
                break
        else:
            raise RuntimeError("the match did not finish within 4,000 batches")
        if kickoff is None:
            raise RuntimeError("no pre-match lineup was confirmed")
        result = match.result()
        other = 1 - match.side
        score = result["score"]
        report = {"fixture": [result[key] for key in ("index", "first", "second", "kind")],
                  "opponent": self.names.country_name(result["second" if other else "first"]),
                  "for": score[match.side], "against": score[other], "kickoff": kickoff, "edits": applied,
                  "engine": "rust" if isinstance(match, rust_match.RustMatch) else "pypy"}
        self.send("resume")
        return report


def load_states(args):
    tables = engine_tables.load()
    if args.goal_dat:
        moments = args.clock or ["2000-06-15T12:00:00", "2000-07-12T16:30:00", "2000-08-03T19:00:00"]
        for moment in moments:
            at = native_new_game.clock(args.year, datetime.fromisoformat(moment))
            yield moment, native_new_game.new_game(args.goal_dat.resolve(), at, args.country)
    else:
        for path in args.save:
            raw = path.read_bytes()
            yield hashlib.sha256(raw).hexdigest(), Image.from_savestate(raw).state(tables)


def run_trial(trial, state, country, profiles, match_count, library):
    if library:
        rust_match.install_desktop(library)
    expected = None
    ledger = []
    for name, profile in profiles.items():
        arena = Arena(state, country)
        try:
            if profile.get("squad", "current") == "assistant":
                selection = arena.worker.session.select_twenty()["selection"]
                if not selection["allowed"]:
                    raise ValueError(f"assistant refused for {name}: {selection['refusal']}")
            else:
                selection = None
            matches = []
            for number in range(match_count):
                row = arena.play(profile, first_match=number == 0)
                matches.append(row)
                print(f"{trial[:19]} {name}: {row['for']}-{row['against']} vs {row['opponent']}", flush=True)
            played = [row["fixture"] for row in matches]
            if expected is not None and played != expected:
                raise ValueError("profiles reached different fixtures; choose a shorter comparison window")
            expected = played
            ledger.append({"trial": trial, "profile": name, "assistant": selection, "matches": matches})
        finally:
            arena.worker.close()
    return ledger


def inspect_first(args):
    _, state = next(load_states(args))
    arena = Arena(state, args.country)
    try:
        arena.pending()
        while (reply := arena.send("next"))["decision"] is None:
            if reply["exhausted"]:
                raise RuntimeError("no pre-match selection available")
        data = reply["events"][-1]["data"]
        decision = reply["decision"]
        packet = arena.send("preview", decision=decision)
        view = PrematchView.from_preview(packet, data, decision=decision, managed_country=args.country)
        display = Image.from_state(packet["state"], engine_tables.load())
        groups = {"eleven": view.eleven, "bench": view.bench, "pool": view.pool, "opponents": view.opponents[:11]}
        report = {}
        for group, words in groups.items():
            cards = []
            for word in filter(None, words):
                card = player_card(display, word)
                cards.append({key: card[key] for key in ("player", "name", "position", "position_name",
                                                        "performance", "skills", "characteristics")}
                             | {"available": view.available(word)})
            report[group] = cards
        print(json.dumps(report, indent=2))
    finally:
        arena.worker.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--save", action="append", type=Path, help="authorized DOSBox-X save at the manager desk; repeat for paired trials")
    source.add_argument("--goal-dat", type=Path, help="authorized GOAL.DAT to generate careers with different startup clocks")
    parser.add_argument("--year", type=int, default=2028)
    parser.add_argument("--clock", action="append", help="ISO date/time for a fresh career; repeat to vary the starting conditions")
    parser.add_argument("--country", type=int, default=16, help="goal2 nation number, 16 for Italy")
    parser.add_argument("--profiles", type=Path, default=Path(__file__).with_name("italy.json"))
    parser.add_argument("--profile", action="append", help="run only this named policy; repeat to select more than one")
    parser.add_argument("--matches", type=int, default=2, help="managed matches per profile and starting state")
    parser.add_argument("--library", type=Path, help="use a compatible goal2rust library for the matches")
    parser.add_argument("--jobs", type=int, default=1, help="parallel starting states")
    parser.add_argument("--inspect", action="store_true", help="list player IDs at the first fixture for manual policies")
    parser.add_argument("--out", type=Path, default=Path("results.json"))
    args = parser.parse_args()
    if sys.implementation.name != "pypy":
        parser.error("run this command under goal2's PyPy 3.11")
    if min(args.matches, args.jobs) < 1:
        parser.error("--matches and --jobs must be positive")
    if args.inspect:
        inspect_first(args)
        return
    try:
        profiles = json.loads(args.profiles.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if not isinstance(profiles, dict) or not profiles:
        parser.error("profiles must be a nonempty object of named policies")
    for name in args.profile or profiles:
        if name not in profiles:
            parser.error(f"unknown profile {name!r}")
        policy = profiles[name]
        if not isinstance(policy, dict) or policy.keys() - PROFILE_FIELDS:
            parser.error(f"profile {name!r} contains unsupported fields")
        if policy.get("squad", "current") not in ("current", "assistant", "natural-pool"):
            parser.error(f"profile {name!r} needs squad 'current', 'assistant', or 'natural-pool'")
        if policy.get("squad") == "natural-pool" and ("formation" not in policy or "swaps" in policy):
            parser.error(f"profile {name!r} needs a formation and no manual swaps for natural-pool selection")
        if type(policy.get("mark_forward", False)) is not bool:
            parser.error(f"profile {name!r} needs a boolean mark_forward value")
        if "formation" in policy:
            posts = policy["formation"]
            if (not isinstance(posts, list) or len(posts) != 11
                    or any(type(post) is not int or not 0 <= post <= 13 for post in posts)
                    or posts.count(0) != 1 or max(Counter(posts).values()) > 3 or "positions" in policy):
                parser.error(f"profile {name!r} needs 11 valid formation posts with one goalkeeper and no positions map")
    profiles = {name: profiles[name] for name in (args.profile or profiles)}
    states = list(load_states(args))
    if len({trial for trial, _ in states}) != len(states):
        parser.error("repeated input would count the same trial twice")
    jobs = [(trial, state, args.country, profiles, args.matches, args.library) for trial, state in states]
    ledger = []
    if args.jobs == 1 or len(jobs) == 1:
        for job in jobs:
            ledger.extend(run_trial(*job))
    else:
        with ProcessPoolExecutor(max_workers=min(args.jobs, len(jobs))) as pool:
            futures = [pool.submit(run_trial, *job) for job in jobs]
            for future in futures:
                ledger.extend(future.result())
    ranking = []
    for name in profiles:
        rows = [match for result in ledger if result["profile"] == name for match in result["matches"]]
        wins = sum(m["for"] > m["against"] for m in rows)
        draws = sum(m["for"] == m["against"] for m in rows)
        scored = sum(m["for"] for m in rows)
        ranking.append(dict(profile=name, wins=wins, draws=draws, losses=len(rows)-wins-draws,
                            points=3*wins+draws, goal_difference=scored-sum(m["against"] for m in rows),
                            goals_for=scored))
    ranking.sort(key=lambda r: (r["points"], r["goal_difference"], r["goals_for"]), reverse=True)
    args.out.write_text(json.dumps(dict(country=args.country, profiles=profiles, ranking=ranking, trials=ledger),
                                  indent=2) + "\n", encoding="utf-8")
    print(json.dumps(ranking, indent=2))


if __name__ == "__main__":
    main()
