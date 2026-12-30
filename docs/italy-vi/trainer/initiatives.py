from audit import csv, rows, ordered, get, json, rd, Counter, Path


def actions(i, e):
    ds = {x["n"]: x for x in e if x["kind"] == "decision"}
    for t in e:
        if t["kind"] != "initiative":
            continue
        d = ds[t["n"]]
        a = d["answer"]
        result = (
            "request"
            if a.get("request_substitution")
            else "change"
            if "substitutions" in a
            else "waiting"
        )
        if result == "change":
            assert a["substitutions"] == [[t["off"], t["on"]]]
            later = next(x for n, x in ds.items() if n > t["n"])
            assert t["on"] in later["eleven"] and t["off"] not in later["eleven"]
        yield t, result


def export():
    def save(name, fields, rows):
        with open(name + ".csv", "w") as f:
            writer = csv.writer(f)
            writer.writerow(fields.split())
            writer.writerows(rows)

    mem = []
    early = []
    cross = []
    comparison = []
    from learning import memo, recall

    past = rd("memory.json")
    for i, e in rows():
        plan = get(e, "plan")
        m = get(e, "memory")
        op = e[-1]["opponent"]
        prior, raw = recall(past, plan["scout"], get(e, "cards"))
        assert (
            prior == m["prior"]
            and [[w, z, c] for (w, z), c in raw.items()] == m["penalties"]
        )
        assert m["chosen"] == plan["marks"]
        past.append(memo(Path(f"logs/{i:02}.jsonl"), 6))
        names = rd(f"logs/{i:02}-names.json")
        mem.append(
            [
                i,
                op,
                " ".join(str(x["report"]) + "/" + str(x["game"]) for x in prior),
                len(prior),
                len(raw),
                sum(str(w) in get(e, "confirmed")["positions"] for w, z in raw),
                m["without"] != m["chosen"],
                json.dumps(m["penalties"]),
                json.dumps(m["without"]),
                json.dumps(m["chosen"]),
            ]
        )
        for t, r in actions(i, e):
            early.append(
                [
                    i,
                    op,
                    t["n"],
                    t["minute"],
                    t["reason"],
                    r,
                    t["off"],
                    names[str(t["off"])],
                    t["on"],
                    names[str(t["on"])],
                    t["post"],
                    *t["energy"],
                    t["lead"],
                    t["shots"],
                    t["last"],
                    json.dumps(t["alternatives"]),
                ]
            )
        for t in e:
            if t["kind"] == "cross":
                cross.append([i, op, t["n"], t["minute"], t["flagged"], t["pairs"]])
            if t["kind"] == "comparison":
                comparison.append(
                    [
                        i,
                        op,
                        t["n"],
                        t["minute"],
                        t["flagged"],
                        t["prior_policy"] != t["no_cross"],
                        t["no_cross"] != t["chosen"],
                        *[
                            json.dumps(t[k])
                            for k in ("prior_policy", "no_cross", "chosen")
                        ],
                    ]
                )
    save(
        "opponents",
        "game opponent reports meetings penalties in_XI changed memory without chosen",
        mem,
    )
    save(
        "initiatives",
        "game opponent stop minute rule action off player on replacement role before after lead shots last_shot candidates",
        early,
    )
    save("defenders", "game opponent stop minute flagged pairs", cross)
    save(
        "comparisons",
        "game opponent stop minute flagged memory_effect cross_effect old_policy with_memory full",
        comparison,
    )
    print(
        "matches, returns, active pairs, changed maps",
        len(mem),
        sum(bool(r[3]) for r in mem),
        sum(r[5] for r in mem),
        sum(r[6] for r in mem),
    )
    print("actions", Counter((r[4], r[5]) for r in early), "cross", cross)


if __name__ == "__main__":
    export()
