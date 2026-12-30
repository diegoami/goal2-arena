"""Use completed match notes only. Association is not attribution."""

import json
from pathlib import Path
from collections import Counter


def memo(path, report):
    events = list(map(json.loads, path.read_text().splitlines()))
    r = events[-1]
    if r["kind"] != "result":
        return
    p = next(x for x in events if x["kind"] == "plan")
    g = next(x for x in events if x["kind"] == "cards")
    names = {
        t["id"]: t["name"]
        for k in ("eleven", "bench", "pool", "opponent")
        for t in g[k]
    }
    marks = {}
    pairs = []
    for x in events:
        if x["kind"] in ("confirmed", "board"):
            marks = x["marks"]
        if (
            x["kind"] == "alert"
            and x["event"] == "goal"
            and x["details"]["team"] != r["side"]
        ):
            z = x["details"].get("player")
            for w, t in marks.items():
                if z and t == z and z in names:
                    pairs.append([int(w), names[int(w)], z, names[z]])
    return dict(
        report=report,
        game=int(path.stem),
        country=p["scout"]["country"],
        opponent=r["opponent"],
        mask=p["scout"]["mask"],
        pairs=pairs,
    )


def recall(history, sc, g):
    prior = [x for x in history if x["country"] == sc["country"]][-3:]
    names = {
        t["id"]: t["name"]
        for k in ("eleven", "bench", "pool", "opponent")
        for t in g[k]
    }
    cost = Counter()
    for x in prior:
        for w, a, z, b in x["pairs"]:
            if names.get(w) == a and names.get(z) == b:
                cost[w, z] = min(15, cost[w, z] + (10 if x["report"] == 6 else 6))
    return prior, cost


def overloaded(pressure):
    return {
        w
        for w, z in pressure
        if len({q for u, q in pressure if u == w and pressure[u, q]}) >= 2
    }


def attack(minute, lead, shots, lastshot, urgent):
    return (
        (minute >= 40 and lead <= -2)
        or (minute >= 45 and lead < 0)
        or (
            minute >= 45
            and lead == 0
            and (shots == 0 or minute - lastshot >= 30 or urgent)
        )
    )


if __name__ == "__main__":
    prior = []
    for report, folder in [(4, "../fourth"), (5, "../fifth")]:
        for path in sorted(Path(folder, "logs").glob("*.jsonl")):
            x = memo(path, report)
            if x:
                prior.append(x)
    Path("memory.json").write_text(json.dumps(prior, indent=2))
    print(len(prior))
