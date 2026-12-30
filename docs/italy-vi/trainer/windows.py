from audit import csv, rows, ordered, get, json, rd, Counter, Path


def windows():
    for i, e in rows():
        d = [t for t in e if t["kind"] == "decision"]
        for index, t in enumerate(d):
            if t["answer"].get("request_substitution") is not True:
                continue
            v = next(
                (
                    x
                    for x in d[index + 1 :]
                    if x["context"]
                    in (
                        "substitution_opportunity",
                        "half_time",
                        "substitution",
                        "post_match",
                    )
                    or x["answer"].get("request_substitution")
                ),
                None,
            )
            actual = next(
                (
                    x
                    for x in d[index + 1 :]
                    if x["context"] in ("substitution", "half_time")
                    and "substitutions" in x["answer"]
                ),
                None,
            )
            ok = v and v["context"] in (
                "substitution_opportunity",
                "half_time",
                "substitution",
            )
            yield dict(
                game=i,
                opponent=e[-1]["opponent"],
                stop=t["n"],
                requested=t["minute"],
                score=ordered(t["score"], e[-1]["side"]),
                next_screen=v["context"] if v else "",
                at=v["minute"] if v else "",
                wait=v["minute"] - t["minute"] if ok else "",
                first_later_change=actual["minute"] if actual else "",
            )


out = list(windows())
with open("windows.csv", "w") as f:
    w = csv.DictWriter(f, out[0])
    w.writeheader()
    w.writerows(out)
print(len(out), "requests")
