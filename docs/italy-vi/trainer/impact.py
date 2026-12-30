"""Descriptive follow-up only, no counterfactual match claims."""

from initiatives import actions
from audit import csv, rows, ordered, get, json, rd, Counter, Path


def impact(i, e):
    result = e[-1]["result"]
    side = e[-1]["side"]
    ds = {x["n"]: x for x in e if x["kind"] == "decision"}
    views = {
        x["n"]: x["board"]["statistics"]["shots"] for x in e if x["kind"] == "board"
    }
    alias = rd(f"logs/{i:02}-names.json")
    for t, label in actions(i, e):
        if label != "change":
            continue
        n = t["n"]
        d = ds[n]
        a, b = t["energy"]
        w = t["off"]
        z = t["on"]
        earlier = e[
            : next(
                j
                for j, r in enumerate(e)
                if r.get("n") == n and r["kind"] == "decision"
            )
        ]
        caution = any(
            x["kind"] == "alert"
            and x["event"] == "booking"
            and x["details"]["player"] == w
            for x in earlier
        )
        old = (
            w in d["injured"]
            or a == 0
            or (
                t["minute"] >= 40
                and ((a <= 8 and b - a >= 3) or (caution and b - a >= 2))
            )
        )
        before = ordered(views[n], side)
        assert t["shots"] == before[0]
        after = ordered(result["board"]["statistics"]["shots"], side)
        scored = [
            x["minute"]
            for x in result["goals"]
            if x["team"] == side and x["player"] == z and x["minute_byte"] < 128
        ]
        observed = next(
            (
                x
                for x in e
                if x["kind"] == "board"
                and x["n"] > n
                and ds[x["n"]]["minute"] >= t["minute"] + 15
            ),
            None,
        )
        yield dict(
            game=i,
            opponent=e[-1]["opponent"],
            decision=n,
            minute=t["minute"],
            rule=t["reason"],
            off=alias[str(w)],
            on=alias[str(z)],
            energy_out=a,
            energy_in=b,
            booked=caution,
            old_condition_met=old,
            lead=t["lead"],
            shots_before=before[0],
            against_before=before[1],
            shots_after=after[0] - before[0],
            against_after=after[1] - before[1],
            next_check=ds[observed["n"]]["minute"] if observed else "FT",
            new_attempts_at_check=ordered(
                observed["board"]["statistics"]["shots"], side
            )[0]
            - before[0]
            if observed
            else after[0] - before[0],
            goals_by_sub=" ".join(map(str, scored)),
        )


if __name__ == "__main__":
    out = [
        r
        for i, e in rows()
        if Path(f"logs/{i:02}-names.json").exists()
        for r in impact(i, e)
    ]
    with open("impact.csv", "w") as f:
        w = csv.DictWriter(f, out[0])
        w.writeheader()
        w.writerows(out)
    print(len(out), sum(t["old_condition_met"] for t in out))
