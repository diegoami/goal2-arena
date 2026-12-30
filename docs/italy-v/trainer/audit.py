from pathlib import Path
import json, csv, sys
from collections import Counter

rd = lambda p: json.loads(Path(p).read_text())


def rows():
    for p in sorted(Path("logs").glob("*.jsonl")):
        events = [json.loads(line) for line in p.read_text().splitlines()]
        if events and events[-1]["kind"] == "result":
            yield int(p.stem), events


def get(seq, k):
    return next((r for r in seq if r["kind"] == k), {})


def ordered(pair, side):
    return [pair[side], pair[1 - side]]


def shape(posts):
    c = Counter(1 if r <= 4 else 2 if r <= 11 else 3 for r in posts if r)
    return "-".join(str(c[t]) for t in (1, 2, 3))


def build():
    last = None
    for i, events in rows():
        rec = events[-1]
        s = rec["side"]
        r = rec["result"]
        g = get(events, "cards")
        decisions = [e for e in events if e["kind"] == "decision"]
        kick = [e for e in decisions if e["context"] == "pre_match"][-1]
        assert (
            kick["answer"]["captain"] in kick["eleven"]
            and len(kick["eleven"]) == 11
            and len(set(kick["eleven"] + kick["bench"])) == 20
        )
        ps = dict(kick["positions"])
        ht, ft = map(lambda k: ordered(r[k], s), ["half_time_score", "score"])
        stats = r["board"]["statistics"]
        cards = {p["id"]: p for k in ["eleven", "bench", "pool"] for p in g[k]}
        assert all(cards[w]["eligible"] for w in kick["eleven"])
        assert sorted(kick["eleven"] + kick["bench"]) == sorted(
            w for w in kick["eleven"] + kick["bench"] if w in cards
        )
        shoot = r.get("shootout")
        if shoot:
            assert shoot["score"] == r["board"]["final_score"]
            assert [
                sum(t["scored"] for t in shoot["kicks"] if t["team"] == j)
                for j in (0, 1)
            ] == shoot["score"]
            taken = [t["player"] for t in shoot["kicks"] if t["team"] == s]
            assert (
                taken
                == next(d for d in decisions if d["context"] == "shootout_order")[
                    "answer"
                ]["shootout_order"][: len(taken)]
            )
        else:
            assert r["score"] == r["board"]["final_score"]
        assert rec["status"] == "complete"
        subs = [x for x in r["substitutions"] if x["team"] == s]
        requested = [
            tuple(e["answer"]["substitutions"][0])
            for e in decisions
            if e["context"] in ("half_time", "substitution")
            and "substitutions" in e["answer"]
        ]
        actual = [(x["off"], x["on"]) for x in subs]
        if requested != actual:
            print("Substitution difference", i, requested, actual, file=sys.stderr)
        for e, f in zip(decisions, decisions[1:]):
            if not e["answer"].get("edit_only"):
                continue
            for bit, on in e["answer"].get("tactics", {}).items():
                assert bool(f["tactics"] & (1 << (int(bit) - 1))) == on, (i, e["n"])
            for w, post in e["answer"].get("positions", {}).items():
                assert dict(f["positions"])[int(w)] == post
        season = get(events, "start").get("calendar", {"year": 2028, "stage": 2})
        changes = len(set(kick["eleven"]) - set(last)) if last else None
        last = kick["eleven"]
        energy = lambda w: cards[w]["characteristics"][2][2]
        yield dict(
            game=i,
            fixture=r["index"],
            year=get(events, "permission")["calendar"]["year"],
            prior_desk_stage=season["stage"],
            competition=rec["competition"],
            opponent=rec["opponent"],
            lines=shape(ps[w] for w in kick["eleven"]),
            venue="home" if s else "away",
            shape=get(events, "plan")["formation"],
            tactics=kick["tactics"],
            changes=changes,
            called_up=len(
                set(kick["eleven"] + kick["bench"]) & set(p["id"] for p in g["pool"])
            ),
            eligible=sum(p["eligible"] for p in cards.values()),
            energy=round(sum(energy(w) for w in kick["eleven"]) / 11, 1),
            lowest=min(energy(w) for w in kick["eleven"]),
            ht_for=ht[0],
            ht_against=ht[1],
            gf=ft[0],
            ga=ft[1],
            extra_time=r.get("extra_time", False),
            shootout="-".join(map(str, ordered(shoot["score"], s))) if shoot else "",
            outcome=("W" if r["winner"] == s else "L")
            if shoot
            else "W"
            if ft[0] > ft[1]
            else "D"
            if ft[0] == ft[1]
            else "L",
            shots=stats["shots"][s],
            faced=stats["shots"][1 - s],
            target=stats["on_target"][s],
            target_against=stats["on_target"][1 - s],
            subs=len(subs),
            yellow=stats["bookings"][s],
            red=stats["red_cards"][s],
            injuries=stats["injuries"][s],
            decisions=len(decisions),
            state=rec["hash"],
        )


if __name__ == "__main__":
    data = list(build())
    with open("results.csv", "w") as f:
        w = csv.DictWriter(f, fieldnames=data[0])
        w.writeheader()
        w.writerows(data)
    for x in data:
        print(
            "{game:02} {opponent:14} {competition:11} {shape} {ht_for}-{ht_against} → {gf}-{ga} shots {shots}-{faced} subs {subs} cards {yellow}/{red} inj {injuries}".format(
                **x
            )
        )
