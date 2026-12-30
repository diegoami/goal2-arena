"""Opponent reading, candidate shapes and individual defensive matchups."""

from functools import lru_cache
from goal2.core.views import team_tactics
from capture import log
from policy import shapes

shapes.update(
    {
        "4-1-4-1": [0, 2, 2, 3, 4, 5, 6, 6, 7, 8, 13],
        "3-6-1": [0, 2, 2, 2, 5, 6, 6, 7, 8, 9, 13],
        "Wide 4-4-2": [0, 2, 2, 3, 4, 5, 6, 10, 11, 12, 13],
        "High right": [0, 2, 2, 3, 4, 5, 6, 7, 9, 11, 13],
    }
)


def scout(image, v):
    country = next(w for w in v.sides if w != 16)
    t = team_tactics(image, country)
    return dict(
        country=country,
        name=t["name"],
        mask=t["byte"],
        rows={r["name"]: r["word"] for r in t["rows"]},
    )


mirror = {3: 4, 4: 3, 7: 8, 8: 7, 10: 11, 11: 10}
best = {
    3: (8, 11),
    4: (7, 10),
    5: (9, 6),
    6: (6, 5),
    7: (8, 4),
    8: (7, 3),
    9: (5, 6),
    10: (4, 8),
    11: (3, 7),
    12: (2,),
    13: (2,),
}


def fit(role, post):
    if role in best[post]:
        return 31 if role == best[post][0] else 22
    if role in mirror and post in mirror:
        return 12 if (role in [3, 7, 10]) != (post in [3, 7, 10]) else -26
    if role in [2, 5, 6] and post not in mirror:
        return 9
    return -5


def skills(p):
    return dict(p["skills"])


def markmap(
    xi, op, us, energy, old=None, booked=(), pressure=None, memory=None, wide=True
):
    # A one-to-one assignment, with a possible gap when the defence is short.
    targets = [w for w in op if op[w]["position"] >= 3]
    men = [w for w in xi if 2 <= xi[w] <= 11]
    from learning import overloaded

    flagged = overloaded(pressure or {}) if wide else set()
    costs = []
    for z in targets:
        r = op[z]["position"]
        s = skills(op[z])
        threat = (55 if r >= 12 else 34 if r >= 9 else 20 if r >= 5 else 0) + max(
            s["shooting"], s["crossing"], s["passing"]
        )
        cols = []
        for w in men:
            p = skills(us[w])
            ability = (2 * p["marking"] + p["tackling"] + energy(w) * 2) / 4
            hits = (pressure or {}).get((w, z), 0)
            penalty = 22 if hits >= 2 else 8 if hits else 0
            penalty += (memory or {}).get((w, z), 0) + (15 if r >= 9 else 4) * (
                w in flagged
            )
            cols.append(
                100
                + threat
                + fit(xi[w], r)
                + ability * (1 + threat / 60)
                + 5 * ((old or {}).get(w) == z)
                - 7 * (w in booked)
                - penalty
            )
        costs.append(cols)

    @lru_cache(None)
    def solve(j, used):
        if j == len(targets):
            return 0, ()
        score, path = solve(j + 1, used)
        result = (score, (0,) + path)
        for k, w in enumerate(men):
            if used >> k & 1:
                continue
            score, path = solve(j + 1, used | 1 << k)
            if score + costs[j][k] > result[0]:
                result = (score + costs[j][k], (w,) + path)
        return result

    _, path = solve(0, 0)
    pairs = {w: t for w, t in zip(path, targets) if w}
    return pairs, [t for t in targets if t not in pairs.values()]


def response(mask, target, weak):
    flag = lambda k: bool(mask & (1 << (k - 1)))
    push, quick, long, hard, full, stand, trap, man = map(flag, range(1, 9))
    guard = target == "guard"
    press = target == "press"
    direct = stand or full or (push and weak)
    plan = {
        1: press or (not guard and not push and not full),
        2: direct or hard or press,
        3: direct,
        4: False,
        5: False if trap or long or quick or guard else True,
        6: not (quick or long or guard),
        7: False,
        8: True,
    }
    reason = [
        "Long and quick to bypass "
        + (
            "stand ground"
            if stand
            else "full-pitch pressure"
            if full
            else "advanced aerial weakness"
        )
        if direct
        else "Short distribution against a retreating block",
        "Release quickly under pressure"
        if plan[2]
        else "Keep the ball to build an opening",
        "Half pitch against the trap"
        if trap
        else "Hold depth against direct play or to guard the table"
        if not plan[5]
        else "Press their buildup across the pitch",
        "Hold the line" if plan[6] else "Drop to protect depth",
        "Attack higher" if plan[1] else "Keep cover behind the ball",
    ]
    return plan, ". ".join(reason) + "."


def decide(i, table, competition, opp, build, us, sc, memory=None):
    op = {p["id"]: p for p in opp if p["eligible"]}
    mask = sc["mask"]
    rows = {t["country"]: t for t in table}
    ours = rows.get(16)
    target = "balanced"
    if competition == "qualifying" and ours and ours["played"] >= 3:
        leaders = max(t["points"] for w, t in rows.items() if w != 16)
        if ours["points"] <= leaders:
            target = "press"
        else:
            target = "guard"
    if (
        competition == "group stage"
        and ours
        and ours["played"] >= 2
        and ours["points"] < 3
    ):
        target = "press"

    def strength(r):
        return max(
            [
                skills(t)["tackling"]
                + skills(t)["marking"]
                - max(0, 10 - t["characteristics"][2][2])
                for t in op.values()
                if t["position"] == r
            ]
            or [15]
        )

    left, right = strength(4), strength(3)
    flank = "left" if left + 4 <= right else "right" if right + 4 <= left else "even"
    aerial = [skills(p)["heading"] for p in op.values() if p["position"] in (1, 2)]
    weak = bool(aerial and sum(aerial) / len(aerial) < 17)
    plan, reason = response(mask, target, weak)
    front = sum(p["position"] >= 12 for p in op.values())
    backs = sum(1 <= p["position"] <= 4 for p in op.values())
    keeper = next((skills(p)["keeping"] for p in opp if p["position"] == 0), 24)
    candidates = {}
    scores = {}
    parts = {}
    reason += f". Keeper rating {keeper}."
    for name, posts in shapes.items():
        xi, q = build(posts)
        marks, gaps = markmap(
            xi, op, us, lambda w: us[w]["characteristics"][2][2], memory=memory
        )
        coverage = sum(
            fit(xi[w], op[z]["position"]) for w, z in marks.items()
        ) / 18 - 7 * len(gaps)
        defence = sum(1 <= r <= 4 for r in posts)
        want = (
            5
            if front >= 3 or (mask & 4 and front >= 2)
            else 3
            if front <= 1 and not mask & 4
            else 4
        )
        match = -2 * abs(defence - want) + 2 * (1 in posts and bool(mask & 4))
        high = 10 if flank == "left" else 11
        attack = (
            (4 if high in posts else 1 if (7 if high == 10 else 8) in posts else 0)
            if flank != "even"
            else 0
        )
        attack += 3 * (
            not mask & 128 and name in ("Left overload", "High right")
        ) + 2 * (bool(mask & 128) and 9 in posts)
        attack += (
            2 * (backs >= 5 and 12 in posts)
            + 3 * (target == "press" and 12 in posts)
            + 2 * (target == "guard" and 5 in posts)
        )
        if keeper < 18:
            attack += sum(
                skills(us[w])["shooting"] / 12
                for w, r in xi.items()
                if r in (9, 12, 13)
            )
        if not mask & 8:
            attack += sum(
                skills(us[w])["dribbling"] / 18
                for w, r in xi.items()
                if r in (10, 11, 13)
            )
        if plan[3]:
            attack += (
                max(skills(us[w])["heading"] for w, r in xi.items() if r >= 12) / 6
            )
        parts[name] = [round(q, 2), round(coverage, 2), match, round(attack, 2)]
        scores[name] = round(q + coverage + match + attack, 2)
        candidates[name] = (xi, marks, gaps)
    pick = max(scores, key=scores.get)
    xi, marks, gaps = candidates[pick]
    reason += (
        f" Their {front} central forwards and {backs} backs affect cover. Our left/right flank faces defensive ratings {left}/{right}. Flank preference {flank}. "
        + (
            "Use a runner against man marking."
            if mask & 128
            else "Consider an overload against zone."
        )
        + f" Table objective {target}."
    )
    log(
        i,
        "plan",
        competition=competition,
        approach=target,
        formation=pick,
        reason=reason,
        scores=scores,
        parts=parts,
        scout=sc,
        team=plan,
        marks=marks,
        gaps=gaps,
        flank=flank,
        weak=weak,
    )
    return xi, target, plan, marks, flank, weak
