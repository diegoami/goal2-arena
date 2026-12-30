# Italy VII · 2028–2036

## Sporting summary

**Italy dismissed the manager after a 0–1 loss to Greece in 2036.** The planned 20-year career ended after 92 matches, with 39 wins, 24 draws and 29 defeats. The best run was the 2034 World Cup quarter-final. Italy were second with a qualifier still to play when the job ended.

Year | Tournament | Qualifying position | Outcome | Last competitive result
---|---|---|---|---
[2028](cup-2028.md) | European Championship | 3 of 4, 7 pts | Did not qualify | Albania 2–0
[2030](cup-2030.md) | World Cup | 2 of 4, 6 pts | Eliminated in round of 16 | France 0–1
[2032](cup-2032.md) | European Championship | 1 of 4, 11 pts | Group stage · 4 of 4, 0 pts | Russia 0–2
[2034](cup-2034.md) | World Cup | 2 of 4, 7 pts | Eliminated in quarter-final | Russia 0–2
[2036](cup-2036.md) | European Championship | 2 of 4, 6 pts | Dismissed after five qualifiers | Greece 0–1

Each cycle links to the full fixture list. Each fixture includes the desk, line-up, bench, custom marking, decisions, screenshots and raw log. Italy’s score comes first.

**W–D–L · goals · shots** by competition. Shootouts count toward the result only.

Competition | Qualifying | Finals | Friendlies
---|---|---|---
2028 | 3–1–2 · 7–5 · 16–27 | — | 5–5–5 · 16–15 · 55–45
2030 | 2–2–2 · 7–4 · 13–20 | 2–1–1 · 2–1 · 9–11 | 6–1–2 · 13–10 · 22–46
2032 | 5–1–0 · 9–2 · 18–18 | 0–0–3 · 1–5 · 4–17 | 3–3–6 · 8–16 · 24–57
2034 | 2–3–1 · 6–4 · 15–17 | 2–2–1 · 6–6 · 12–22 | 2–4–3 · 7–7 · 17–38
2036 | 3–0–2 · 8–7 · 15–19 | — | 4–1–1 · 10–7 · 14–20
All cycles | 15–7–7 · 37–22 · 77–101 | 4–3–5 · 9–12 · 25–50 | 20–14–17 · 54–55 · 132–206

[Fixture data](results.csv) · [Rotation follow-up](rotation.csv) · [Trainer](trainer/) · [Opening review](opening.md) · [Issue #2](https://github.com/diegoami/goal2-arena/issues/2)

## Energy across fixtures

From game 4 the trainer compares the selected XI with the same shape selected for this match alone. It uses the visible fixture order, appearances over the last two games, current energy and the strongest natural players at each post. Exact recovery times are unknown. A friendly directly before competition allows up to 13 points of selection cost, falling to 7 with an intervening friendly and 3 with two more friendlies. The last visible friendly gets the same protection as a pre-qualifier. Group games allow 4 points. Other competitive games allow at most 2. A replacement must have at least 10 energy. Any extra friendly appearance is recorded separately.

200 starting places changed. Of 162 occasions with no later appearance in that game and a matching card at the next fixture, 84 returned at 12/14 or better and 32 started. These are repeated player observations, not an estimate of energy saved.

## Audit

92 consecutive matches, 977 desktop screenshots and 2044 live decisions, including multiple edits at one stoppage. 12 marking requests differed at the following readback. See the JSONL records for retries. Screens were rendered from saved desks, live decision packets and final boards. The saves and game data stay private.

## What the choices tell us

The trainer started 60 games in 5-3-2 and 32 in 5-4-1. All 92 confirmed lineups had a free sweeper. Both shapes could produce chances, but the finals totals were 25 shots for Italy to 50 against. Even at full energy the side struggled to generate shots. A useful next test would compare releasing one flank earlier against keeping both full-backs deep, tracking shots and counters conceded. The formations faced different opponents and this single run cannot isolate their effects.

[Spain](91.md) and [Greece](92.md) illustrate why results alone can mislead. One shot beat Spain. Five shots did not beat Greece. The final game started at 13.7/14 average energy. At 62 minutes Santoro advanced, then Farina replaced Grassi up front. Greece held on.

## How the career ended

The game marked the manager as dismissed, leaving no active managed country. The native save writer requires exactly one, so it rejected the terminal state after full time. The last playable save is after match 91. A single isolated recovery replay from that checkpoint matched all 113 logged entries through the final review, including 22 decisions, after excluding only worker request and decision sequence numbers. The recovered result and terminal state are labelled in the [log](logs/92.jsonl). No new career was joined to this one.

The [terminal record](logs/92-terminal.json) and [table](logs/92-table.json) come from that recovery. The screenshot below uses the game’s native desk with a [read-only adapter](trainer/terminal_screen.py) because an ended career cannot be reopened as a normal save. No state was changed to restore the job.

![Dismissal at the Italy desk](shots/92-dismissal.png)
