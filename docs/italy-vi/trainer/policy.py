from capture import Path, canonical_hash, encode, log, json
from arena import Image, engine_tables, player_card
from goal2.desktop import native_tournament
from goal2.game.native_extended import words
from goal2.game.native_roster_move import move_player
from goal2.game.match_board import stopped_board
from goal2.game.native_season_save import decode
import gzip

shapes = {
    "4-3-3": [0, 2, 2, 3, 4, 5, 6, 9, 10, 11, 13],
    "3-5-2": [0, 2, 2, 2, 5, 6, 7, 8, 9, 12, 13],
    "4-5-1": [0, 2, 2, 3, 4, 5, 6, 7, 8, 9, 13],
    "Diamond": [0, 2, 2, 3, 4, 5, 6, 6, 9, 12, 13],
    "5-4-1": [0, 1, 2, 2, 3, 4, 5, 7, 8, 9, 13],
    "3-4-3": [0, 2, 2, 2, 5, 7, 8, 9, 10, 11, 13],
    "4-2-4": [0, 2, 2, 3, 4, 5, 6, 10, 11, 12, 13],
    "Left overload": [0, 2, 2, 3, 4, 5, 6, 8, 9, 10, 13],
    "4-4-2": [0, 2, 2, 3, 4, 5, 7, 8, 9, 12, 13],
    "5-3-2": [0, 1, 2, 2, 3, 4, 5, 7, 8, 12, 13],
}


def desk(i, a, value):
    c = decode(Path(f"states/{i - 1:02}.native").read_bytes())
    view = native_tournament.read(c)
    group = next(
        (v for v in (view.finals()["groups"] or []) if v["managed"]), None
    ) or next((v for v in (view.tournament()["groups"] or []) if v["managed"]), {})
    table = group.get("rows", [])
    image, cal = a.calendar()
    core, pool = words(c.state)
    cards = {w: player_card(image, w) for w in core + pool if w}
    moves = []
    for out in core[11:]:
        if not out:
            continue
        post = cards[out]["club_position"]
        for w in pool:
            if not w:
                continue
            p = cards[w]
            if (
                p["club_position"] != post
                or p["characteristics"][2][2] < 11
                or p["readiness"] in ("suspended", "injured")
            ):
                continue
            gain = value(p, post) - value(cards[out], post)
            if gain >= 9:
                moves.append((gain, out, w, post))
    log(i, "desk", table=table, options=len(moves))
    if not moves:
        return table
    gain, out, w, post = max(moves)
    reply = move_player(c.state, out, w)
    before = canonical_hash(c.state)
    if not reply["refusal"]:
        c.publish_management(
            reply["state"],
            action="squad-move",
            revision=c.revision,
            input_hash=reply["input_hash"],
            output_hash=reply["output_hash"],
        )
        path = Path(f"states/desk{i:02}.native")
        path.write_bytes(encode(c))
        c = decode(path.read_bytes())
        assert w in words(c.state)[0] and out in words(c.state)[1]
        a.send("open", state=c.state)
    log(
        i,
        "exchange",
        off=out,
        on=w,
        role=post,
        gain=round(gain, 1),
        before=before,
        after=canonical_hash(a.worker.session.state),
        refusal=reply["refusal"],
        options=[
            {
                k: cards[j][k]
                for k in (
                    "name",
                    "age",
                    "caps",
                    "characteristics",
                    "skills",
                    "readiness",
                )
            }
            for j in (out, w)
        ],
    )
    return table


def watch(i, n, a, d):
    packet = a.send("stopped_preview", decision=n)
    with gzip.open(f"private/{i:02}-{n}.gz", "wt", compresslevel=1) as f:
        json.dump(packet, f)
    img = Image.from_state(packet["state"], engine_tables.load())
    board = stopped_board(img.memory_component())
    from goal2.game.stopped_view import StoppedMatchView
    from matchup import scout

    v = StoppedMatchView.from_packet(
        packet,
        request=packet["request"],
        decision=packet["preview"]["decision"],
        managed_country=16,
        data=packet["data"],
    )
    now = scout(img, v)
    op = {w: player_card(img, w) for w in v.opponents[1:11] if w and v.available(w)}
    log(
        i,
        "board",
        n=n,
        board=board,
        stars={w: player_card(img, w)["performance"] for w in d["eleven"] if w},
        opposition=now,
        posts={w: p["position"] for w, p in op.items()},
        marks={w: v.marking_word(w) for w in v.eleven if w and v.record(w)[16] & 64},
    )
    return board["statistics"]["shots"], v, now, op
