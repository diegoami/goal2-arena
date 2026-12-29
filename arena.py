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

from goal2.core.views import FINALS_STAGES, Memory, history, player_card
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


def natural_pool_xi(view, image, formation, *, locked=False, fallback=False):
    """Pick each post from eligible club-position matches in the squad and pool."""
    candidates = view.squad if locked else (*view.squad, *view.pool)
    selected = set()
    for post, count in Counter(formation).items():
        eligible = [
            word for word in candidates if view.available(word) and view.record(word)[7] == post
            and not wrong_foot(word, view.record(word), post)
        ]
        if not fallback and len(eligible) < count:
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
    if len(selected) < len(formation):
        reserves = [word for word in candidates if view.available(word) and word not in selected]
        reserves.sort(key=lambda word: (word not in view.eleven, -view.record(word)[14], word))
        selected.update(reserves[:len(formation) - len(selected)])
    if len(selected) != len(formation):
        raise ValueError("the available roster cannot fill the formation")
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

    def calendar(self):
        image = Image.from_state(self.worker.session.state, engine_tables.load())
        mem = Memory(image)
        stage, season, start = mem.game(0x3C), mem.game(0x38, 2), mem.game(0x3A, 2)
        year = start + 2 * season - 2 * (mem.game(0x40) != int(stage > 4))
        return image, {"stage": stage, "season": season, "year": year,
                       "sacked": bool(mem.game(0x47 + mem.game(1)))}

    def pending(self, cycle_end=None):
        for _ in range(90 if cycle_end is not None else 30):
            if cycle_end is not None:
                _, calendar = self.calendar()
                if calendar["sacked"] or calendar["season"] >= cycle_end and calendar["stage"] == 2:
                    return None
            match = self.worker.session.pending_match
            if match is not None:
                if match.side is None or match.opts["managed"] != self.country:
                    raise RuntimeError("the worker handed off a match without the requested manager")
                self.send("configure", post_match_review=True)
                return match
            self.send("press")
        raise RuntimeError("no managed fixture or end of cycle reached within the Play limit")

    def snapshot(self, decision, data):
        packet = self.send("preview", decision=decision)
        return PrematchView.from_preview(packet, data, decision=decision, managed_country=self.country)

    def eligibility_swaps(self, view, *, locked=False, fallback=False):
        candidates = view.bench if locked else (*view.bench, *view.pool)
        reserves = [word for word in candidates if view.available(word)]
        swaps = []
        for starter in view.eleven:
            if view.available(starter):
                continue
            position = view.record(starter)[6]
            replacement = next((word for word in reserves if view.record(word)[6] == position), None)
            if replacement is None and fallback:
                replacement = next((word for word in reserves if (view.record(word)[7] == 0) == (position == 0)), None)
            if replacement is None:
                raise ValueError(f"no eligible same-position replacement for starter {starter}")
            reserves.remove(replacement)
            swaps.append([starter, replacement])
        return swaps

    def play(self, profile, *, first_match, cycle_end=None):
        match = self.pending(cycle_end)
        if match is None:
            return None
        _, calendar = self.calendar()
        locked = cycle_end is not None and calendar["stage"] in FINALS_STAGES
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
                            selected = natural_pool_xi(view, image, profile["formation"], locked=locked,
                                                       fallback=cycle_end is not None)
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
                        swaps = self.eligibility_swaps(self.snapshot(decision, data), locked=locked,
                                                       fallback=cycle_end is not None)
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
                        out_of_position = [word for word in view.eleven if view.record(word)[7] != posts[word]]
                        wrong_flank = [word for word in view.eleven if wrong_foot(word, view.record(word), posts[word])]
                        if set(view.eleven) != selected or (cycle_end is None and (out_of_position or wrong_flank)):
                            raise ValueError("the natural pool XI or its positions were not applied")
                        kickoff.update(out_of_position=out_of_position, wrong_flank=wrong_flank)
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
                elif context == "shootout_order" and cycle_end is not None:
                    answer = {"shootout_order": data["available"]}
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
        if cycle_end is not None:
            report.update(calendar=calendar, kind=self.names.kind_name(result["kind"]),
                          shootout=result.get("shootout"), winner=result.get("winner"))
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


def run_trial(trial, state, country, profiles, match_count, library, cycle_dir=None):
    if library:
        rust_match.install_desktop(library)
    expected = None
    ledger = []
    for name, profile in profiles.items():
        arena = Arena(state, country)
        try:
            cycle_end = None
            if cycle_dir is not None:
                _, start = arena.calendar()
                if start["stage"] != 2 or start["sacked"]:
                    raise ValueError("a full cycle requires a fresh stage-2 manager desk")
                cycle_end = start["season"] + 2
            if profile.get("squad", "current") == "assistant":
                selection = arena.worker.session.select_twenty()["selection"]
                if not selection["allowed"]:
                    raise ValueError(f"assistant refused for {name}: {selection['refusal']}")
            else:
                selection = None
            matches = []
            for number in range(match_count if cycle_end is None else 300):
                row = arena.play(profile, first_match=number == 0, cycle_end=cycle_end)
                if row is None:
                    break
                matches.append(row)
                print(f"{trial[:19]} {name}: {row['for']}-{row['against']} vs {row['opponent']}", flush=True)
            else:
                if cycle_end is not None:
                    raise RuntimeError("full cycle reached the 300-match limit")
            played = [row["fixture"] for row in matches]
            if cycle_end is None and expected is not None and played != expected:
                raise ValueError("profiles reached different fixtures; choose a shorter comparison window")
            expected = played
            run = {"trial": trial, "profile": name, "assistant": selection, "matches": matches}
            if cycle_end is not None:
                image, finish = arena.calendar()
                past = history(image, country)
                run.update(start=start, finish=finish, history=past["results"], honours=past["successes"],
                           outcome="sacked" if finish["sacked"] else "completed")
                key = hashlib.sha256(f"{trial}\n{name}".encode()).hexdigest()[:16]
                (cycle_dir / f"{key}.json").write_text(json.dumps(run, indent=2) + "\n", encoding="utf-8")
                print(f"{trial[:19]} {name}: {run['outcome']} after {len(matches)} matches, desk {finish}", flush=True)
            ledger.append(run)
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
    parser.add_argument("--full-cycle", action="store_true", help="run from the fresh desk through continental and World Cup cycles")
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
    if args.full_cycle:
        cycle_dir = args.out.with_suffix("").with_name(args.out.stem + "-cycles")
        cycle_dir.mkdir(parents=True, exist_ok=True)
        jobs = [(trial, state, args.country, {name: profile}, 0, args.library, cycle_dir)
                for trial, state in states for name, profile in profiles.items()]
    else:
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
    if args.full_cycle:
        for row in ranking:
            runs = [run for run in ledger if run["profile"] == row["profile"]]
            row.update(completed=sum(run["outcome"] == "completed" for run in runs),
                       sacked=sum(run["outcome"] == "sacked" for run in runs),
                       competition_results=[{"trial": run["trial"], "history": run["history"]} for run in runs])
    else:
        ranking.sort(key=lambda r: (r["points"], r["goal_difference"], r["goals_for"]), reverse=True)
    args.out.write_text(json.dumps(dict(country=args.country, profiles=profiles, ranking=ranking, trials=ledger,
                                        full_cycle=args.full_cycle),
                                  indent=2) + "\n", encoding="utf-8")
    print(json.dumps(ranking, indent=2))


if __name__ == "__main__":
    main()
