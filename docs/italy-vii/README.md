# Italy VII · 2028–2048 | Opening three fixtures

**Italy lead qualifying Group 6 with two points from one game.** Schillaci scored the only goal against France. Northern Ireland and Albania had yet to play at that table update. Qualification remains open. Italy split the two friendlies.

| Fixture | Competition | Italy first | Shots | On target |
|---|---|---:|---:|---:|
| [Russia](01.md) | Friendly | 0–1 | 2–6 | 1–1 |
| [France](02.md) | Qualifying | 1–0 | 1–2 | 1–0 |
| [Hungary](03.md) | Friendly | 2–1 | 3–2 | 2–1 |

**Qualifying** 1–0–0, goals 1–0, shots 1–2. **Friendlies** 1–0–1, goals 2–2, shots 5–8. Each fixture links to its XI, marking assignments, bench, live decisions, desktop screenshots and full JSONL.

![Qualifying table after France](shots/02-table.png)

## Three decisions worth reviewing

**Russia, 30′, 0–0.** Russia stood ground. We tried quick, long passes and kept Baresi free behind seven markers. With no shots after half an hour, Mariani moved from holding midfield to attacking midfield and the team pushed forward. The [individual screen](shots/01-personal-12-2584.png) and decision 12 in the [log](logs/01.jsonl) show that Mariani still had a personal stay-back order. His position changed but his effective instruction conflicted with the attack. Kiryakov scored in the 85th minute. We cannot pin the defeat on that conflict.

**France, 58′, 1–0.** We played half pitch against the offside trap. Schillaci scored after 15 minutes with Italy’s only shot. Vierchowod had dropped to 8/14 energy, so Gallo came in at 14/14. His assignment to Sauzée was missing at decision 64. The trainer retried and confirmed it at 66. At 62 minutes Italy slowed the passing. France finished without a shot on target. One shot of our own still leaves very little margin.

**Hungary, 62′, 1–1.** After Illes equalized and Hungary went down a player, Berti moved forward. Italy used the friendly to change four players together, including Sala for Valentini and reserve sweeper Romano for Baresi. Both incoming players had 14/14 energy. The winner was Berti’s 73rd-minute penalty. The substitution sequence alone cannot explain the win.

## Verification and outstanding work

The trainer managed three consecutive desk-to-desk fixtures without prompts or rerolls. All three started in 5-3-2 with Baresi unassigned and both forwards free. All 77 recorded live management decisions retained the five defensive posts and man-to-man team setting. These include repeated edits at the same stoppage. Four missing assignments were subsequently confirmed after retries. No 5-4-1 start or finals lock yet.

The first three games used [366302f](https://github.com/diegoami/goal2-arena/commit/366302ffa2064a78945bd3910bb8d34cc4b5e75b). For fixture four the trainer now reserves the stay-back override for the sweeper and lets the holder follow team orders. Verify the next midfield promotion live. The conservative standings check still needs schedule and tiebreaker work. Follow [issue #2](https://github.com/diegoami/goal2-arena/issues/2) for the remaining career.

## Reproduction and continuity

The [trainer](trainer/) uses goal2 32d041db, arena d85dda0 and authorized local game data. Each game season spans two years. Start at season 0 in 2028 and stop at season 10 stage 2 in 2048 or dismissal. No prior opponent memory. The end state hash of each completed fixture matches the next start. Screens were rendered in the game UI from recorded states and boards. Private saves, match packets and game files stay local.

To reproduce the opening policy, use the linked commit in a private working directory with PYTHONPATH pointing at goal2 and goal2-arena, DAT pointing at GOAL.DAT and KIT at the desktop library. Create states, private, logs and shots directories. Run `pypy3.11 init.py` once and `pypy3.11 cycle.py 1 3`. Scores can vary. The current [check script](trainer/check.py) reads the published logs from this directory with `python trainer/check.py`. The rendering scripts use the desktop virtual environment and profile in the parent directory.
