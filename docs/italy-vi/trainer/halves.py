from audit import *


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


def compare(i, e):
    g = get(e, "cards")
    players = {p["id"]: p for k in ("eleven", "bench", "pool") for p in g[k]}
    d = next(x for x in e if x.get("context") == "half_time")
    alias = rd(f"logs/{i:02}-names.json")
    E = lambda w: d["condition"][str(w)][0]
    positions = dict(d["positions"])
    for w in d["eleven"]:
        if not w or positions[w] < 9:
            continue
        r = positions[w]
        for z in d["bench"]:
            if not z:
                continue
            p = players[z]
            delta = value(p, r) - value(players[w], r) + 1.5 * (E(z) - E(w))
            reason = (
                "other role"
                if p["club_position"] != r
                else "lower energy"
                if E(z) < E(w)
                else "score below -6"
                if delta < -6
                else "passes fit check"
            )
            yield dict(
                game=i,
                opponent=e[-1]["opponent"],
                stop=d["n"],
                post=r,
                starter=alias[str(w)],
                out_id=w,
                starter_energy=E(w),
                reserve=alias[str(z)],
                in_id=z,
                natural=p["club_position"],
                reserve_energy=E(z),
                starter_score=value(players[w], r),
                reserve_score=value(p, r),
                adjusted=round(delta, 2),
                fit=reason,
            )


out = [
    r
    for i, e in rows()
    if Path(f"logs/{i:02}-names.json").exists()
    for r in compare(i, e)
]
with open("interval.csv", "w") as f:
    w = csv.DictWriter(f, out[0])
    w.writeheader()
    w.writerows(out)
for t in out:
    if t["game"] == 16 and t["post"] == t["natural"]:
        print(
            t["post"],
            t["starter"],
            t["reserve"],
            t["starter_energy"],
            t["reserve_energy"],
            t["adjusted"],
            t["fit"],
        )
