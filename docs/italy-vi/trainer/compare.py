"""Re-score the same visible stopped view with and without the new rule."""

from audit import csv, rows, ordered, get, json, rd, Counter, Path
from matchup import markmap
from goal2.game.stopped_view import StoppedMatchView
from arena import Image, engine_tables, player_card
import gzip


def assess(i, e):
    g = get(e, "cards")
    us = {p["id"]: p for k in ("eleven", "bench", "pool") for p in g[k]}
    ds = {x["n"]: x for x in e if x["kind"] == "decision"}
    side = e[-1]["side"]
    alias = rd(f"logs/{i:02}-names.json")
    for a in e:
        if a["kind"] == "alert" and a["details"].get("name"):
            alias.setdefault(str(a["details"].get("player")), a["details"]["name"])

    def name(w):
        return alias.get(str(w), str(w)) if w else "—"

    pressure = Counter()
    booked = set()
    threat = {}
    for j, t in enumerate(e):
        if (
            t["kind"] == "alert"
            and t["event"] == "booking"
            and t["details"]["team"] == side
        ):
            booked.add(t["details"]["player"])
        if t["kind"] == "threat":
            z = t["scorer"]
            threat[z] = t
            if t["prior_marker"]:
                pressure[t["prior_marker"], z] += 1
        if t["kind"] != "reassess":
            continue
        n = t["n"]
        z = t["scorer"]
        d = ds[n]
        p = threat[z]
        packet = json.load(gzip.open(f"private/{i:02}-{n}.gz"))
        img = Image.from_state(packet["state"], engine_tables.load())
        v = StoppedMatchView.from_packet(
            packet,
            request=packet["request"],
            decision=packet["preview"]["decision"],
            managed_country=16,
            data=packet["data"],
        )
        op = {w: player_card(img, w) for w in v.opponents[1:11] if w and v.available(w)}
        current = {int(w): a for w, a in get(e[j:], "review_marks")["actual"].items()}
        live = {w: dict(d["positions"])[w] for w in current}

        def pick(penalty, new_rules):
            result, _ = markmap(
                live,
                op,
                us,
                lambda w: d["condition"][str(w)][0],
                current,
                booked,
                penalty,
                {(w, q): v for w, q, v in get(e, "memory")["penalties"]}
                if new_rules
                else {},
                new_rules,
            )
            return next((w for w, q in result.items() if q == z), None)

        orig = pick(pressure, False)
        new = pick(pressure, True)
        assert new == t["preferred"], (i, t, new)
        later = [h for h in e[j:] if h["kind"] == "board"]
        seen = next(
            (h["n"] for h in later if new and h["marks"].get(str(new)) == z), None
        )
        posted = next(
            (
                h["n"]
                for h in e[j:]
                if h["kind"] == "decision"
                and new
                and h["answer"].get("marking", {}).get(str(new)) == z
            ),
            None,
        )
        if new == t["old"]:
            posted = None
        yield dict(
            game=i,
            opponent=e[-1]["opponent"],
            goal=p["minute"],
            scorer=name(z) + (" (OG)" if z in us else ""),
            scorer_id=z,
            prior=name(p["prior_marker"]),
            stop=n,
            minute=d["minute"],
            current=name(t["old"]),
            baseline=name(orig),
            preferred=name(new),
            changed=orig != new,
            posted=posted,
            seen=seen,
            marker_id=new,
            held=new == t["old"],
        )


if __name__ == "__main__":
    result = [
        r
        for i, e in rows()
        if Path(f"logs/{i:02}-names.json").exists()
        for r in assess(i, e)
    ]
    if result:
        with open("reassess.csv", "w") as f:
            w = csv.DictWriter(f, result[0])
            w.writeheader()
            w.writerows(result)
        print(len(result), "reviews")
