import json
from pathlib import Path
from goal2.game.season import canonical_hash
from goal2.game.native_season_save import encode
from goal2.game.season_publication import SeasonCampaign


def save(i, state):
    Path(f"states/{i:02}.native").write_bytes(encode(SeasonCampaign(state)))
    return canonical_hash(state)


def log(i, kind, **data):
    with open(f"logs/{i:02}.jsonl", "a") as f:
        print(json.dumps(dict(kind=kind, **data), default=str), file=f)


def stop(i, n, e, answer, why, side):
    d = e["data"]
    log(
        i,
        "decision",
        n=n,
        context=d["context"],
        minute=e["minute"],
        score=e["score"],
        side=side,
        answer=answer,
        why=why,
        **{
            k: d.get(k)
            for k in (
                "eleven",
                "bench",
                "positions",
                "injured",
                "substitutions_left",
                "substitutions_now",
                "tactics",
                "request_substitution",
                "available",
                "role",
                "current",
            )
        },
        condition={
            w: [bytes.fromhex(h)[14] * 14 // 32, bytes.fromhex(h)[16] & 56]
            for w, h in d.get("player_records", [])
            if w in d.get("eleven", []) + d.get("bench", [])
        },
    )


def roster(i, a, n, d):
    from arena import Image, engine_tables, player_card

    v = a.snapshot(n, d)
    image = Image.from_state(
        a.send("preview", decision=n)["state"], engine_tables.load()
    )
    groups = {}
    for k, words in [
        ("eleven", v.eleven),
        ("bench", v.bench),
        ("pool", v.pool),
        ("opponent", v.opponents[:11]),
    ]:
        groups[k] = []
        for w in filter(None, words):
            p = player_card(image, w)
            groups[k].append(
                dict(
                    id=w,
                    eligible=v.available(w),
                    **{
                        x: p[x]
                        for x in (
                            "name",
                            "position",
                            "club_position",
                            "foot",
                            "cards",
                            "readiness",
                            "skills",
                            "characteristics",
                            "age",
                            "caps",
                            "goals",
                            "tactics",
                        )
                    },
                )
            )
    log(i, "cards", **groups)
    return groups, v


def end(i, a, m):
    r = m.result()
    a.send("resume")
    h = save(i, a.worker.session.state)
    log(
        i,
        "result",
        side=m.side,
        opponent=a.names.country_name(r["first" if m.side else "second"]),
        competition=a.names.kind_name(r["kind"]),
        result=r,
        hash=h,
        status=a.worker.session.observe().status,
    )
    print(i, r["index"], r["score"], h, flush=True)
