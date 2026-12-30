"""Italy 2046 World Cup campaign."""

from goal2.game.native_roster_move import check_pool_pick
from capture import Path, canonical_hash, log, save, end, roster, stop
from policy import desk, watch, Image, engine_tables
from matchup import decide, scout, response, markmap
import clock_only
import learning
import json
from arena import Arena, history, FINALS_STAGES, rust_match, live_marking_targets
from goal2.ui.saves import load
from goal2.game.native_season_save import decode
import os, sys, time

rust_match.install_desktop(Path(os.environ["KIT"]))
i = int(sys.argv[1]) if len(sys.argv) > 1 else 1
past = (
    json.loads(Path("memory.json").read_text()) if Path("memory.json").exists() else []
)
past.extend(learning.memo(Path(f"logs/{j:02}.jsonl"), 6) for j in range(1, i))
state = decode(Path(f"states/{i - 1:02}.native").read_bytes()).state
a = Arena(state, 16)
send = a.send
a.send = lambda act, **fields: send(
    act, **(fields | ({"frames": True} if act == "configure" else {}))
)


def edit(**k):
    return dict(edit_only=True, **k)


def energy(p):
    return p["characteristics"][2][2]


roles = [
    "keeping kicking control",
    "marking tackling passing",
    "tackling marking heading",
    "tackling crossing marking",
    "tackling crossing marking",
    "marking tackling passing",
    "passing control tackling",
    "crossing passing dribbling",
    "crossing passing dribbling",
    "passing control shooting",
    "crossing dribbling feinting",
    "crossing dribbling feinting",
    "heading shooting control",
    "shooting control dribbling",
]


def quality(p, r):
    s = dict(p["skills"])
    return sum(x * s[k] for x, k in zip([0.5, 0.3, 0.2], roles[r].split())) * 100 / 24


def value(p, r):
    c = p["club_position"]
    side = "left" if r in [3, 7, 10] else "right" if r in [4, 8, 11] else ""
    return round(
        0.7 * quality(p, r)
        + (20 * energy(p) + 10 * p["characteristics"][1][2]) / 14
        - (10 if energy(p) < 7 else 0)
        - (0 if r == c else 12)
        - (12 if side and p["foot"] in ("left", "right") and side != p["foot"] else 0)
        - 200 * ((c == 0) != (r == 0)),
        2,
    )


def select(groups, v, locked, sc, memory):
    global cards, target, plan, assigned, flank, weak
    players = groups["eleven"] + groups["bench"] + ([] if locked else groups["pool"])
    cards = {p["id"]: p for p in players}
    avail = [w for w in cards if cards[w]["eligible"]]
    front = [p for p in groups["opponent"] if p["position"] >= 12]

    def build(shape):
        xi = {}
        for post in shape:
            w = max(
                (w for w in avail if w not in xi),
                key=lambda w: (
                    value(cards[w], post)
                    + 4 * (w in v.eleven)
                    + (
                        6
                        if competition == "friendly"
                        and cards[w]["age"] <= 23
                        and cards[w]["caps"] < 10
                        and energy(cards[w]) >= 11
                        else 0
                    )
                ),
            )
            xi[w] = post
        return xi, sum(value(cards[w], r) for w, r in xi.items()) / 11

    x, q = build([0, 2, 2, 3, 4, 5, 7, 8, 9, 12, 13])
    y, h = build([0, 1, 2, 2, 3, 4, 5, 7, 8, 12, 13])
    x, target, plan, assigned, flank, weak = decide(
        i, table, competition, groups["opponent"], build, cards, sc, memory
    )
    bench = {}
    for r in [0, 2, 3, 4, 5, 7, 8, 12, 13]:
        choices = [w for w in avail if w not in x and w not in bench]
        if not choices:
            break
        w = max(choices, key=lambda w: value(cards[w], r) + 2 * (w in v.bench))
        bench[w] = r
    log(
        i,
        "selection",
        xi=x,
        bench=bench,
        locked=locked,
        opposing_forwards=len(front),
        four=round(q, 2),
        five=round(h, 2),
        rankings={
            r: sorted([(w, value(cards[w], r)) for w in avail], key=lambda t: -t[1])[:5]
            for r in range(14)
        },
    )
    return x, bench


def pairs(old, new):
    return [
        [x, y]
        for x, y in zip(
            [w for w in old if w not in new], [w for w in new if w not in old]
        )
    ]


def play(m):
    global cards, target, competition
    competition = a.names.kind_name(m.opts["kind"])
    phase = 0
    recheck = False
    deferred = set()
    conceded = {}
    pressure = {}
    current = {}
    notice = set()
    checks = [30, 52, 62, 76]
    attacking_change = False
    alerts_seen = set()
    shifted = False
    quiet = set()
    enemy_red = False
    changes_seen = set()
    lost_mark = False
    active_mark = None
    updated = set()
    used = set()
    seen = set()
    dismissed = set()
    booked = set()
    repaired = set()
    restore = {}
    for _ in range(6000):
        r = a.send("next", count=32)
        if r["exhausted"]:
            break
        n = r["decision"]
        urgent = False
        for event in r["events"]:
            kind = event["kind"]
            if kind in ("set_piece", "substitution", "player_tactics"):
                log(
                    i,
                    "observed",
                    event=kind,
                    minute=event["minute"],
                    details=event["data"],
                )
            if kind == "sending_off" and event["data"].get("team") != m.side:
                enemy_red = True
            if kind == "substitution":
                urgent = True
            if kind in ("sending_off", "booking", "goal", "injury"):
                info = event["data"]
                if info.get("team") == m.side:
                    if kind == "booking":
                        booked.add(info["player"])
                    if kind == "sending_off":
                        dismissed.add(info["player"])
                if (
                    kind == "goal"
                    and info.get("team") != m.side
                    and info.get("player")
                    and info.get("minute_byte", 0) < 128
                ):
                    z = info["player"]
                    w = next((k for k, t in current.items() if t == z), None)
                    conceded[z] = conceded.get(z, 0) + 1
                    if w:
                        pressure[w, z] = pressure.get((w, z), 0) + 1
                    notice.add(z)
                    log(
                        i,
                        "threat",
                        scorer=z,
                        prior_marker=w,
                        goals=conceded[z],
                        minute=event["minute"],
                    )
                urgent = urgent or kind in ("goal", "sending_off", "injury", "booking")
                log(i, "alert", event=kind, minute=event["minute"], details=info)
        if not n:
            if urgent or recheck:
                recheck = False
                log(i, "event_review", response=a.send("pause"))
            elif checks and r.get("frames") and r["frames"][-1]["minute"] >= checks[0]:
                minute = checks.pop(0)
                log(i, "pause_request", minute=minute, response=a.send("pause"))
            continue
        e = r["events"][-1]
        d = e["data"]
        c = d["context"]
        minute = e["minute"]
        side = m.side
        lead = e["score"][side] - e["score"][1 - side]
        assert not d.get("refused"), d.get("refused")
        ans = {}
        why = "Play on"
        flags = {}
        if c == "pre_match":
            if not phase:
                g, v = roster(i, a, n, d)
                pick = next(p["id"] for p in g["pool"] if p["eligible"])
                permission = check_pool_pick(a.worker.session.state, pick)["refusal"]
                log(
                    i,
                    "permission",
                    calendar=a.calendar()[1],
                    candidate=pick,
                    refusal=permission,
                )
                sc = scout(
                    Image.from_state(
                        a.send("preview", decision=n)["state"], engine_tables.load()
                    ),
                    v,
                )
                prior, memory = learning.recall(past, sc, g)
                xi, b = select(g, v, bool(permission), sc, memory)
                opponents = {p["id"]: p for p in g["opponent"] if p["eligible"]}
                control, _ = markmap(xi, opponents, cards, lambda w: energy(cards[w]))
                log(
                    i,
                    "memory",
                    prior=prior,
                    penalties=[[w, z, q] for (w, z), q in memory.items()],
                    without=control,
                    chosen=assigned,
                )
                live_mask = sc["mask"]
                base = plan.copy()
                pending_marks = {}
                attempted = set()
                lastshot = 0
                lastcount = 0
                phase = 1
                sw = pairs(v.eleven, xi)
                if sw:
                    ans = edit(substitutions=sw)
                    why = "Refresh starters by role, condition and opponent front line"
            if not ans and phase == 1:
                phase = 2
                sw = pairs(d["bench"], b)
                if sw:
                    ans = edit(substitutions=sw)
                    why = (
                        "Cover keeper, back four, central and wide midfield and striker"
                    )
            if not ans and phase == 2:
                phase = 3
                changes = {w: p for w, p in xi.items() if dict(d["positions"])[w] != p}
                if changes:
                    ans = edit(positions=changes)
                    why = "Restore assigned posts after exchanges"
            if not ans and phase == 3:
                phase = 4
                v = a.snapshot(n, d)
                marks = {w: assigned.get(w, 0) for w in v.eleven if v.can_mark(w)}
                assert all(
                    t
                    in live_marking_targets(
                        w, v.eleven, v.opponents, v.players, v.setup
                    )
                    for w, t in marks.items()
                )
                ans = edit(tactics=plan, marking=marks)
                why = f"Counter {sc['name']} using {len(assigned)} mirrored or best available assignments. Keep forwards free."
            if not ans and phase == 4:
                phase = 5
                v = a.snapshot(n, d)
                own = {}
                for w, post in xi.items():
                    wanted = {}
                    if post == 5:
                        wanted = {1: False}
                    if post in (3, 4, 7, 8, 10, 11):
                        forward = (post in (3, 7, 10) and flank == "left") or (
                            post in (4, 8, 11) and flank == "right"
                        )
                        wanted = {
                            1: forward or (post >= 7 and flank == "even" and plan[1])
                        }
                    for t in range(1, 5):
                        if v.own_override(w, t) != wanted.get(t):
                            own.setdefault(w, {})[t] = wanted.get(t)
                if own:
                    ans = edit(own_tactics=own)
                    why = "Use the preferred flank, retain the holder and clear inherited overrides."
            if not ans:
                assert set(d["eleven"]) == set(xi) and all(
                    dict(d["positions"])[w] == p for w, p in xi.items()
                )
                assert all(
                    bool(d["tactics"] & (1 << (k - 1))) == t for k, t in plan.items()
                )
                v = a.snapshot(n, d)
                assert all(
                    v.own_override(w, t) == val
                    for w, ts in own.items()
                    for t, val in ts.items()
                )
                assert all(v.marking_goal(w) == t for w, t in assigned.items())
                cap = max(
                    v.captain_choices,
                    key=lambda w: (
                        cards[w]["characteristics"][-1][-1],
                        energy(cards[w]),
                        cards[w]["caps"],
                    ),
                )
                ans = {"captain": cap}
                current = dict(assigned)
                active_mark = next(
                    ((w, v.marking_goal(w)) for w in v.eleven if v.marking_goal(w)),
                    None,
                )
                log(
                    i,
                    "confirmed",
                    captain=cap,
                    personal={
                        w: {
                            t: v.own_override(w, t)
                            for t in range(1, 5)
                            if v.own_override(w, t) != None
                        }
                        for w in v.eleven
                    },
                    marks={w: v.marking_goal(w) for w in v.eleven},
                    positions=xi,
                )
                why = "XI, posts and team tactics verified. Captain by leadership, then energy and caps."
        elif c == "post_match":
            ans = {"post_match_exit": True}
            why = "Close review and complete round"
        elif c == "set_piece":
            skill = {2: "crossing", 3: "penalties", 4: "shooting", 5: "kicking"}[
                d["role"]
            ]
            candidates = [w for w in d["available"] if w in cards]
            taker = (
                max(
                    candidates,
                    key=lambda w: (
                        dict(cards[w]["skills"])[skill],
                        dict(cards[w]["skills"])["passing"],
                    ),
                )
                if candidates
                else None
            )
            ans = {"taker": taker}
            flags = {"choice_answer": True}
            why = "Best offered " + skill + " with passing as tie-break"
        elif c == "shootout_order":
            ans = {
                "shootout_order": sorted(
                    d["available"],
                    key=lambda w: (
                        dict(cards[w]["skills"])["penalties"] if w in cards else 0
                    ),
                    reverse=True,
                )[: d["takers"]]
            }
            why = "Highest penalty skill first"
        elif c == "substitution_opportunity":
            ans = {"opportunity": "accept"}
            why = "Open the bench to recheck availability"
        elif c in ["half_time", "pause", "substitution", "extra_time"]:
            records = {w: bytes.fromhex(z) for w, z in d.get("player_records", [])}
            pos = dict(d["positions"])
            E = lambda w: records[w][14] * 14 // 32
            eligible = lambda w: (
                w
                and w in records
                and w in cards
                and 0 < records[w][14] < 128
                and not records[w][16] & 0xA4
            )
            shots, v, now, op = watch(i, n, a, d)
            live = {
                w: pos[w]
                for w in d["eleven"]
                if w and v.available(w) and w not in dismissed
            }
            current = {
                w: (v.marking_word(w) if v.record(w)[16] & 64 else None) for w in live
            }
            if pending_marks:
                log(
                    i,
                    "mark_check",
                    n=n,
                    requested=pending_marks,
                    actual={w: current.get(w) for w in pending_marks},
                )
                for w, z in pending_marks.items():
                    if (current.get(w) or 0) != z and (w, z) not in deferred:
                        recheck = True
                        deferred.add((w, z))
                        log(i, "retry", n=n, word=w, goal=z, context=c)
                pending_marks = {}
            if now["mask"] != live_mask:
                live_mask = now["mask"]
                base, reason = response(live_mask, target, weak)
                log(i, "opponent_change", n=n, scout=now, reason=reason)
            if shots[side] > lastcount:
                lastshot = minute
                lastcount = shots[side]
            stale = (
                minute >= 30
                and lead <= 0
                and (
                    (not lastcount and shots[1 - side] >= 2)
                    or (minute >= 60 and minute - lastshot >= 30)
                )
            )
            chase = (
                (lead < 0 and (minute >= 45 or lead <= -2 or target == "press"))
                or stale
                or (lead == 0 and target == "press")
            )
            if stale:
                log(i, "stalled", minute=minute, n=n, shots=shots)
            protect = (
                lead > 0
                and minute >= 60
                and not (target == "press" and lead == 1 and minute < 80)
            )
            changes = dict(base)
            changes.update(
                {
                    1: chase or (not protect and base[1]),
                    2: chase or (not protect and base[2]),
                    5: False
                    if protect or live_mask & 64
                    else (chase and minute >= 70) or base[5],
                }
            )
            if restore:
                post = {w: z for w, z in restore.items() if w in live and pos[w] != z}
                if post:
                    ans = edit(positions=post)
                    why = "Restore vacated role after emergency exchange"
                restore = {}
            for lost in (
                dismissed
                | (set(d["injured"]) if not d["substitutions_left"] else set())
            ) - repaired:
                if ans:
                    break
                role = pos.get(lost, xi.get(lost))
                repaired.add(lost)
                if role in [1, 2, 3, 4]:
                    cover = [
                        w
                        for w in d["eleven"]
                        if w
                        and w not in dismissed
                        and pos[w] >= 5
                        and w not in d["injured"]
                    ]
                    if cover:
                        choose = max(
                            cover,
                            key=lambda w: (
                                value(cards[w], role)
                                + 20 * (pos[w] == {3: 7, 4: 8}.get(role, 5))
                            ),
                        )
                        ans = edit(positions={choose: role})
                        why = f"Repair defensive post {role} after loss of {lost}"
            if not ans and c in ("pause", "half_time", "substitution"):
                for w in sorted(booked):
                    if (
                        w in d["eleven"]
                        and w not in dismissed
                        and w not in quiet
                        and records[w][15] & 136 == 136
                    ):
                        ans = edit(own_tactics={w: {4: False}})
                        quiet.add(w)
                        why = "Booked player on hard tackling. Switch him to avoid injury."
                        break
            if (
                not ans
                and not shifted
                and c in ("pause", "half_time", "substitution")
                and (enemy_red and lead <= 0 or chase and minute >= 60 or stale)
            ):
                sw = next(
                    (w for w in d["eleven"] if pos[w] == 1 and w not in dismissed), None
                )
                dm = next(
                    (w for w in d["eleven"] if pos[w] == 5 and w not in dismissed), None
                )
                if sw or dm:
                    shifted = True
                    ans = edit(positions={sw or dm: 6 if sw else 9})
                    why = (
                        "Use the spare defender in midfield or move the holder behind the strikers. "
                        + (
                            "Opponent down a player."
                            if enemy_red
                            else "Shot drought."
                            if stale
                            else "Chasing the match."
                        )
                    )
            for k, t in changes.items():
                if ans:
                    break
                if bool(d["tactics"] & (1 << (k - 1))) != t and (minute, k) not in seen:
                    ans = edit(tactics={k: t})
                    seen.add((minute, k))
                    why = (
                        "Respond to shot drought"
                        if stale
                        else "Push for a goal"
                        if chase
                        else "Protect lead"
                        if protect
                        else "Match current opposition settings"
                    )
                    break
            flagged = learning.overloaded(pressure)
            if flagged - alerts_seen:
                log(
                    i,
                    "cross",
                    n=n,
                    minute=minute,
                    flagged=sorted(flagged),
                    pairs=list(pressure),
                )
                alerts_seen.update(flagged)
            if not ans and c != "extra_time":
                opts = []
                for w in d["eleven"]:
                    if not w or w not in records or records[w][16] & 32:
                        continue
                    injury = w in d["injured"] or E(w) == 0
                    for z in d["bench"]:
                        if (
                            not eligible(z)
                            or z in used
                            or (not injury and cards[z]["club_position"] != pos[w])
                            or ((pos[w] == 0) != (cards[z]["club_position"] == 0))
                        ):
                            continue
                        gap = E(z) - E(w)
                        if injury or (
                            minute >= 40
                            and pos[w]
                            and ((E(w) <= 8 and gap >= 3) or (w in booked and gap >= 2))
                        ):
                            opts.append(
                                (
                                    (
                                        200
                                        + value(cards[z], pos[w])
                                        + 18 * (cards[z]["club_position"] == pos[w])
                                        if injury
                                        else 0
                                    )
                                    + gap
                                    + 2 * bool(w in booked),
                                    w,
                                    z,
                                    injury,
                                )
                            )
                tactical = {}
                if d["substitutions_left"] > 1:
                    for w, r in live.items():
                        need = (
                            not attacking_change
                            and r in (9, 10, 11, 12, 13)
                            and learning.attack(
                                minute, lead, lastcount, lastshot, target == "press"
                            )
                        )
                        if not need and w not in flagged:
                            continue
                        for z in d["bench"]:
                            if (
                                not eligible(z)
                                or z in used
                                or z in live
                                or E(z) < E(w)
                                or cards[z]["club_position"] != r
                            ):
                                continue
                            gain = (
                                value(cards[z], r)
                                - value(cards[w], r)
                                + 1.5 * (E(z) - E(w))
                            )
                            if gain < -6:
                                continue
                            if w in flagged:
                                reason = "Cross-assignment cover"
                            elif need:
                                reason = "Early attacking change"
                            else:
                                continue
                            score = (65 if w in flagged else 35) + gain
                            opts.append((score, w, z, False))
                            tactical[w, z] = reason
                why = "Hold under condition, cover and remaining-budget rules."
                if opts and d["substitutions_left"] > 0:
                    _, w, z, injury = max(opts)
                    if (
                        injury
                        or minute
                        >= (
                            86
                            if competition
                            not in ("friendly", "qualifying", "group stage")
                            else 82
                        )
                        or d["substitutions_left"] > 1
                    ):
                        why = f"Post {pos[w]} energy {E(w)} to {E(z)}. Injury {injury}, booked {bool(w in booked)}."
                        special = tactical.get((w, z)) if not injury else None
                        if special:
                            why = special + ". " + why
                            log(
                                i,
                                "initiative",
                                n=n,
                                minute=minute,
                                reason=special,
                                off=w,
                                on=z,
                                post=pos[w],
                                energy=[E(w), E(z)],
                                shots=shots[side],
                                last=lastshot,
                                lead=lead,
                                alternatives=[
                                    [u, t, round(q, 2)]
                                    for q, u, t, _ in opts
                                    if (u, t) in tactical
                                ],
                            )
                        if c == "pause" and not d["request_substitution"]:
                            ans = edit(request_substitution=True)
                        elif d["substitutions_now"] and c != "pause":
                            ans = edit(substitutions=[[w, z]])
                            used.add(w)
                            restore = {z: pos[w]}
                        if (
                            special == "Early attacking change"
                            and "substitutions" in ans
                        ):
                            attacking_change = True
            if not ans and c in ("pause", "half_time", "substitution"):
                proposed, gaps = markmap(
                    live, op, cards, E, current, booked, pressure, memory
                )
                if notice or flagged:
                    neutral, _ = markmap(
                        live, op, cards, E, current, booked, pressure, {}, False
                    )
                    local, _ = markmap(
                        live, op, cards, E, current, booked, pressure, memory, False
                    )
                    log(
                        i,
                        "comparison",
                        n=n,
                        minute=minute,
                        prior_policy=neutral,
                        no_cross=local,
                        chosen=proposed,
                        flagged=sorted(flagged),
                    )
                for z in sorted(notice):
                    log(
                        i,
                        "reassess",
                        n=n,
                        scorer=z,
                        goals=conceded[z],
                        old=next((w for w in current if current[w] == z), None),
                        preferred=next((w for w in proposed if proposed[w] == z), None),
                    )
                notice.clear()
                diff = {
                    w: proposed.get(w, 0)
                    for w in live
                    if v.marking_targets(w)
                    and proposed.get(w, 0) in v.marking_targets(w)
                    and proposed.get(w, 0) != (current.get(w) or 0)
                }
                # Send one change per refresh. Never let a refused pair starve another.
                diff = next(
                    (
                        {w: z}
                        for w, z in diff.items()
                        if (
                            c,
                            tuple(sorted(live.items())),
                            tuple((u, p["position"]) for u, p in op.items()),
                            ((w, z),),
                        )
                        not in attempted
                    ),
                    {},
                )
                key = (
                    c,
                    tuple(sorted(live.items())),
                    tuple((w, p["position"]) for w, p in op.items()),
                    tuple(sorted(diff.items())),
                )
                log(i, "review_marks", n=n, actual=current, wanted=proposed, gaps=gaps)
                if diff and key not in attempted:
                    attempted.add(key)
                    pending_marks = diff
                    ans = edit(marking=diff)
                    why = "Reassess after conceding. " if pressure else ""
                    why += "Refresh legal pairs for current players, positions, fatigue and bookings."
            if ans:
                flags[c + "_edit"] = True
        else:
            raise ValueError(c)
        stop(i, n, e, ans, why, side)
        a.send("answer", decision=n, answer=ans, **flags)
    else:
        raise RuntimeError("limit")
    end(i, a, m)


try:
    while i <= 65:
        path = Path(f"logs/{i:02}.jsonl")
        if path.exists():
            path.rename(path.with_suffix(f".attempt{int(time.time())}"))
        log(
            i,
            "start",
            calendar=a.calendar()[1],
            hash=canonical_hash(a.worker.session.state),
        )
        table = desk(i, a, value)
        m = None
        for _ in range(90):
            cal = a.calendar()[1]
            if cal["sacked"] or cal["season"] >= int(
                Path("end-season.txt").read_text()
            ):
                break
            if a.worker.session.pending_match is not None:
                m = a.pending()
                break
            a.send("press")
        else:
            raise RuntimeError("No fixture or season boundary")
        if m is None:
            image, cal = a.calendar()
            log(
                i,
                "end",
                calendar=cal,
                history=history(image, 16),
                hash=save(i, a.worker.session.state),
            )
            print("END", cal)
            break
        play(m)
        past.append(learning.memo(path, 6))
        i += 1
finally:
    a.worker.close()
