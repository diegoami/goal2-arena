# Italy IV · Reading the opposition

<!-- sporting-summary -->

## Sporting summary

**Italy won both qualifying groups but went out in the group stage at both tournaments.**

### 2040 European Championship

**Qualifying** · First with 9 points (3–3–0). Italy qualified unbeaten.

**Finals group** · Fourth with one point. [Portugal 1–1](19.md), [Wales 0–1](20.md), [Germany 2–4](21.md).

**Friendlies** · 4–3–5 in 12 games.

### 2042 World Cup

**Qualifying** · First with 9 points (4–1–1). Italy qualified two points ahead of Belgium.

**Finals group** · Third with three points. [Ivory Coast 0–0](37.md), [Venezuela 1–0](38.md), [Sweden 1–2](39.md).

Ivory Coast also had three points and the same goals for and against. The table placed Italy below them without explaining the tiebreak.

**Friendlies** · 3–4–2 in 9 games.

Records show wins–draws–losses. Scores list Italy first. A win earns two points.

<!-- end-sporting-summary -->

[Issue #1](https://github.com/diegoami/goal2-arena/issues/1) · [First cycle](../italy) · [Second cycle](../italy-ii) · [Third cycle](../italy-iii) · [Interactive journal](https://github.com/diegoami/goal2-arena/raw/refs/heads/walkthrough/italy-2040-2042/docs/italy-iv/Italy.html) · [Match log](#match-log) · [Trainer source and tests](trainer) · [Screenshots](shots)

**39 matches · 1231 decision stops · 108 substitutions · 2 Italian injuries**

Read [the live counters against Switzerland](02.md), [a failed mark and retry against Luxembourg](05.md), [a missed substitution against Wales](20.md) and [Germany’s two marked scorers](21.md). The [separate Wales test](wales.jsonl) stopped immediately after the game accepted the new forward. The [Belgium interruption](interruption.json) shows the original rejected batch at 76 minutes.

**Tactical evidence** · [Opponent and Italy settings](matchups.csv) · [14 formation scores per game](templates.csv) · [Opening assignments](pairs.csv) · [Opponent switches](opponent-changes.csv) · [Coverage by stop](live-coverage.csv) · [Live marking requests and confirmations](mark-checks.csv) · [Most recent observation before conceding](conceded.csv)

**Career evidence** · [Results](results.csv) · [Every decision](decisions.csv) · [Squad exchanges](desk.csv) · [Permissions](permissions.csv) · [Player pool](players.csv) · [Rotation](rotation.csv) · [Captains](captains.csv) · [Restarts](restarts.csv) · [Review statistics](reviews.csv) · [Substitutions](substitutions.csv) · [Events](events.csv) · [Five scouting snapshots](scouting.csv) · [Younger players](youth.csv) · [Raw logs](logs)

01   /   Decision coverage

## Can a complete marking map still fail?

Italy went unbeaten in European qualifying, then took one point from three games in the finals. Against Germany, both opposing forwards had assigned markers. Each scored twice inside 24 minutes. The trainer could repair a missing assignment but had no rule to question a pairing that kept conceding.

This fourth report follows the same Italy career through 163 fixtures in total. The trainer made the decisions. I reviewed the logs and tested a missed opportunity against Wales on a copy. All scores in the text put Italy first.

Italy topped World Cup qualifying on nine points from six games, then drew 0–0 with Ivory Coast, beat Venezuela 1–0 and lost 1–2 to Sweden. The game awards two points for a win. Italy finished third, level with second-placed Ivory Coast on three points, two goals scored and two conceded. The displayed table does not explain the tie. Italy exited both finals at the group stage. The manager kept the job and reached the 2044 qualifying desk.

### What the game confirmed

| Question | Observed | Interpretation |
| --- | --- | --- |
| Did Italy follow the proposed counters? | 13 stand-ground opponents met long and quick passing. 29 traps met half pitch. 11 matches had both signals. | These counts describe the kickoff. They overlap. |
| Did the opponent change tactics? | 50 transitions in the visible switches over 21 fixtures. | One transition may change several settings. Only changes visible at reviews are counted. |
| Did the shape adapt? | 10 of 14 templates used. 5 different line counts. | The game counts wingers in midfield, so compare posts as well as formation labels. |
| Was coverage complete? | 291 of 291 targeted outfield positions explicitly marked at kickoff. | Targets exclude opposing keepers, central defenders and sweepers. Italian strikers and centre-forwards stayed free. |
| Did live edits persist? | 184 instructions including releases. 173 confirmed at once, 9 first seen later, 2 never confirmed. | A later match to the requested instruction may follow a retry. The totals count requests, not distinct players. |
| Was the scorer marked? | 41 of 41 goals against had a named pairing at the previous observation. | This is a snapshot before the goal. The game does not establish whether the defender tracked the run or caused the goal. |

### What each counter met

These are overlapping sets of fixtures classified by the opponent’s opening instructions. Shots and goals below are totals, Italy first. Each opponent can change tactics mid-match. None of these rows isolates the effect of one setting.

| Opponent opens | Games | Italy long + quick | Italy half pitch | Shots | Goals | First example |
| --- | --- | --- | --- | --- | --- | --- |
| Stand ground | 13 | 13 | 13 | 40–62 | 21–21 | [01 · Belgium](01.md) |
| Sag back | 26 | 14 | 24 | 79–74 | 31–20 | [02 · Switzerland](02.md) |
| Offside trap | 29 | 19 | 29 | 85–105 | 38–32 | [01 · Belgium](01.md) |
| Play safe | 10 | 8 | 8 | 34–31 | 14–9 | [06 · Yugoslavia](06.md) |
| Full pitch | 13 | 13 | 13 | 40–69 | 21–22 | [03 · Portugal](03.md) |
| Half pitch | 26 | 14 | 24 | 79–67 | 31–19 | [01 · Belgium](01.md) |
| Go in hard | 25 | 17 | 23 | 75–84 | 31–26 | [01 · Belgium](01.md) |
| Avoid injury | 14 | 10 | 14 | 44–52 | 21–15 | [07 · Eire](07.md) |
| Man to man | 29 | 20 | 27 | 87–116 | 40–34 | [01 · Belgium](01.md) |
| Zone | 10 | 7 | 10 | 32–20 | 12–7 | [05 · Luxembourg](05.md) |
| Quick pass | 26 | 19 | 26 | 77–101 | 37–31 | [01 · Belgium](01.md) |
| Keep ball | 13 | 8 | 11 | 42–35 | 15–10 | [09 · Greece](09.md) |
| Long passes | 26 | 20 | 26 | 82–104 | 39–31 | [02 · Switzerland](02.md) |
| Short passes | 13 | 7 | 11 | 37–32 | 13–10 | [01 · Belgium](01.md) |
| Push forward | 28 | 19 | 28 | 91–102 | 40–30 | [02 · Switzerland](02.md) |
| Stay back | 11 | 8 | 9 | 28–34 | 12–11 | [01 · Belgium](01.md) |

### Selections that changed with the stakes

Italy started the return against Eire a point behind Belgium. The trainer pushed with two central forwards and two wingers against zone. It then guarded a one-point lead against Belgium, who had played one fewer game. In the last three qualifiers Italy allowed zero shots. That run does not explain the European finals defeats or settle which approach is stronger.

| Game | Their mask | Our mask | Shape | Table objective | Shots | Score |
| --- | --- | --- | --- | --- | --- | --- |
| [01 · Belgium](01.md) | 234 | 135 | 3-5-2 | balanced | 3–2 | 2–0 |
| [07 · Eire](07.md) | 71 | 128 | High right | balanced | 2–2 | 1–2 |
| [24 · Eire](24.md) | 71 | 134 | Left overload | balanced | 3–3 | 2–0 |
| [27 · Belgium](27.md) | 234 | 135 | 3-5-2 | balanced | 3–4 | 0–1 |
| [28 · Cyprus](28.md) | 141 | 134 | High right | balanced | 7–5 | 1–1 |
| [29 · Eire](29.md) | 71 | 135 | 4-2-4 | press | 6–0 | 2–0 |
| [30 · Belgium](30.md) | 234 | 134 | 3-5-2 | guard | 2–0 | 2–0 |
| [31 · Cyprus](31.md) | 141 | 134 | High right | guard | 5–0 | 2–0 |

One career provides no reliable estimate of a tactical advantage. There was no randomized control. Selection, opponent strength and match situations all changed. The evidence supports claims about legal decisions and their readbacks.

02   /   Film room

## Decisions worth challenging

### A change of pace against [02 · Switzerland](02.md)

Switzerland opened with quick, long passes and a trap. Italy sat deeper, chose quick short passes and kept a spare defender. At 26 the opponent changed to keep ball and short passing. Italy stood its ground. At 55 Switzerland switched to stand ground and quick passing. Italy went long and dropped deeper, while keeping half pitch. At 71 the opponent extended its press to the full pitch. Italy was already protecting a three-goal lead.

| Minute | Switzerland | Next visible response |
| --- | --- | --- |
| 26 | Keep ball, short | Stand ground · stop 44 |
| 32 | Injured target 546 replaced | 2759 takes 556 · stop 47 |
| 46 | Injured target 551 replaced | 2760 takes 560 · stop 50 |
| 55 | Quick pass, stand ground | Long passes then sag back · stops 52–53 |
| 71 | Full pitch | Retain the defensive plan |

**Switzerland · 32 minutes**

![Switzerland · 32 minutes](shots/02-rival-46.png)

**D’Angelo · replacement target confirmed**

![D’Angelo · replacement target confirmed](shots/02-after-47-2759.png)

### Same signals, different teamsheets

Against Luxembourg, the same opening opposition settings produced a high right winger in [05 · Luxembourg](05.md) and a conventional 4-4-2 in [08 · Luxembourg](08.md). Both lineups covered eight targets. The later game ended with a 7–0 shot advantage, compared with 1–1 earlier. The second shape won its internal comparison by just 0.14. A small change in selection weights could have reversed that choice.

### Who should have tracked Germany’s two forwards?

Germany’s centre-forward 230 scored at 5 and 24. Striker 240 scored at 10 and 18. Italy needed a win and used two forwards. At 30 the trainer moved its holder up. It never tried exchanging the two centre-backs’ targets or restoring a spare defender. A useful next rule would trigger a review after the same player scores twice, then compare the cost of switching markers with keeping the current cover. See [21 · Germany](21.md), [16 · Spain](16.md) and [17 · Albania](17.md).

| Germany goal | Scorer ID | Last observed Italy marker | Last check |
| --- | --- | --- | --- |
| 5 | 230 | 2760 | Kickoff |
| 10 | 240 | 2586 | 6 |
| 18 | 240 | 2586 | 11 |
| 24 | 230 | 2760 | 18 |

### When like-for-like becomes too strict

[20 · Wales](20.md) · At 76 Italy were level with Wales and had two changes. Cattaneo had moved into attacking midfield and was down to 3/14 energy. De Angelis had 13/14 but played centre-forward. The trainer rejected a cross-role change. On a separate copy the game accepted a request at 76 and a swap at 79, with one substitution remaining. Italy could legally have added a second forward. The copy ended there. It cannot say whether Wales would still have scored.

**Career · Cattaneo at 76**

![Career · Cattaneo at 76](shots/wales-held.png)

**Copy · De Angelis on at 79**

![Copy · De Angelis on at 79](shots/wales-alternative.png)

### Why check a marking edit twice?

[01 · Belgium](01.md) · The worker accepted seven named targets together at preview. A live batch of three failed. I restarted from the same uncompleted fixture and matched 23 decision records and the situation at the 24th. The trainer then issued changes individually. At 87 an event named the requested mark but the next player view lacked it. Starting in match five the trainer requested a fresh pause after a missing readback. In [05 · Luxembourg](05.md), 2929 had no visible mark at stop 25. The retry showed 331 at stop 27.

| Context | Requested | Immediate | Later only | Unconfirmed |
| --- | --- | --- | --- | --- |
| half time | 3 | 3 | 0 | 0 |
| pause | 98 | 98 | 0 | 0 |
| substitution | 83 | 72 | 9 | 2 |

03   /   Select a fixture

## Match log

Italy first throughout the written log. Game screens list the home team first. Select a match to see the choices. Select a screenshot to enlarge it.

| No. | Opponent | Year | Type | Venue | Intent | Lines | Half | Full | Shots | Subs | Stops |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | [01 · Belgium](01.md) | 2040 | friendly | home | 3-5-2 | 3-5-2 | 1–0 | 2–0 | 3–2 | 5 | 36 |
| 02 | [02 · Switzerland](02.md) | 2040 | qualifying | home | 5-4-1 | 5-4-1 | 1–0 | 3–0 | 5–3 | 1 | 27 |
| 03 | [03 · Portugal](03.md) | 2040 | friendly | away | 5-4-1 | 5-4-1 | 1–2 | 3–3 | 3–6 | 4 | 37 |
| 04 | [04 · France](04.md) | 2040 | friendly | away | 4-5-1 | 4-5-1 | 0–0 | 0–1 | 1–4 | 4 | 32 |
| 05 | [05 · Luxembourg](05.md) | 2040 | qualifying | away | High right | 4-5-1 | 1–0 | 1–1 | 1–1 | 1 | 28 |
| 06 | [06 · Yugoslavia](06.md) | 2040 | friendly | home | High right | 4-5-1 | 1–1 | 2–3 | 3–7 | 4 | 38 |
| 07 | [07 · Eire](07.md) | 2040 | friendly | home | High right | 4-5-1 | 0–2 | 1–2 | 2–2 | 5 | 41 |
| 08 | [08 · Luxembourg](08.md) | 2040 | qualifying | home | 4-4-2 | 4-4-2 | 1–0 | 1–0 | 7–0 | 1 | 23 |
| 09 | [09 · Greece](09.md) | 2040 | friendly | away | High right | 4-5-1 | 0–0 | 0–0 | 2–1 | 4 | 29 |
| 10 | [10 · Austria](10.md) | 2040 | qualifying | away | Left overload | 4-5-1 | 0–0 | 0–0 | 3–2 | 1 | 26 |
| 11 | [11 · Austria](11.md) | 2040 | qualifying | home | High right | 4-5-1 | 1–1 | 1–1 | 3–2 | 1 | 28 |
| 12 | [12 · Switzerland](12.md) | 2040 | qualifying | away | 4-4-2 | 4-4-2 | 1–0 | 1–0 | 1–4 | 2 | 30 |
| 13 | [13 · R.C.S](13.md) | 2040 | friendly | home | 4-3-3 | 4-5-1 | 0–0 | 1–0 | 3–7 | 3 | 29 |
| 14 | [14 · Norway](14.md) | 2040 | friendly | away | 4-4-2 | 4-4-2 | 1–0 | 2–1 | 5–3 | 5 | 41 |
| 15 | [15 · Finland](15.md) | 2040 | friendly | home | 3-5-2 | 3-5-2 | 0–0 | 2–0 | 2–1 | 4 | 32 |
| 16 | [16 · Spain](16.md) | 2040 | friendly | away | 4-3-3 | 4-5-1 | 1–2 | 2–3 | 2–4 | 4 | 35 |
| 17 | [17 · Albania](17.md) | 2040 | friendly | home | 4-3-3 | 4-5-1 | 1–3 | 1–3 | 5–5 | 2 | 34 |
| 18 | [18 · Turkey](18.md) | 2040 | friendly | away | 4-3-3 | 4-5-1 | 1–0 | 1–1 | 3–2 | 4 | 32 |
| 19 | [19 · Portugal](19.md) | 2040 | group stage | home | Left overload | 4-5-1 | 1–0 | 1–1 | 1–8 | 1 | 33 |
| 20 | [20 · Wales](20.md) | 2040 | group stage | home | 4-5-1 | 4-5-1 | 0–0 | 0–1 | 1–3 | 0 | 14 |
| 21 | [21 · Germany](21.md) | 2040 | group stage | home | 4-4-2 | 4-4-2 | 1–4 | 2–4 | 3–6 | 0 | 25 |
| 22 | [22 · Switzerland](22.md) | 2042 | friendly | away | 4-4-2 | 4-4-2 | 1–1 | 1–1 | 4–3 | 4 | 43 |
| 23 | [23 · Russia](23.md) | 2042 | friendly | home | Diamond | 4-4-2 | 0–1 | 1–1 | 3–5 | 4 | 31 |
| 24 | [24 · Eire](24.md) | 2042 | qualifying | away | Left overload | 4-5-1 | 1–0 | 2–0 | 3–3 | 2 | 25 |
| 25 | [25 · England](25.md) | 2042 | friendly | away | 4-2-4 | 4-4-2 | 1–1 | 2–1 | 3–6 | 4 | 35 |
| 26 | [26 · Romania](26.md) | 2042 | friendly | home | 5-4-1 | 5-4-1 | 0–1 | 1–2 | 2–4 | 5 | 43 |
| 27 | [27 · Belgium](27.md) | 2042 | qualifying | home | 3-5-2 | 3-5-2 | 0–0 | 0–1 | 3–4 | 1 | 25 |
| 28 | [28 · Cyprus](28.md) | 2042 | qualifying | home | High right | 4-5-1 | 0–0 | 1–1 | 7–5 | 2 | 38 |
| 29 | [29 · Eire](29.md) | 2042 | qualifying | home | 4-2-4 | 4-4-2 | 2–0 | 2–0 | 6–0 | 1 | 21 |
| 30 | [30 · Belgium](30.md) | 2042 | qualifying | away | 3-5-2 | 3-5-2 | 1–0 | 2–0 | 2–0 | 2 | 26 |
| 31 | [31 · Cyprus](31.md) | 2042 | qualifying | away | High right | 4-5-1 | 2–0 | 2–0 | 5–0 | 1 | 19 |
| 32 | [32 · Uruguay](32.md) | 2042 | friendly | home | 4-2-4 | 4-4-2 | 1–0 | 2–1 | 4–6 | 4 | 32 |
| 33 | [33 · Hong Kong](33.md) | 2042 | friendly | home | Diamond | 4-4-2 | 1–1 | 1–1 | 2–3 | 5 | 41 |
| 34 | [34 · Brazil](34.md) | 2042 | friendly | home | 4-3-3 | 4-5-1 | 1–2 | 2–3 | 5–4 | 4 | 38 |
| 35 | [35 · Algeria](35.md) | 2042 | friendly | home | High right | 4-5-1 | 2–1 | 3–1 | 4–4 | 5 | 47 |
| 36 | [36 · Germany](36.md) | 2042 | friendly | away | 5-3-2 | 5-3-2 | 0–1 | 1–1 | 3–7 | 5 | 45 |
| 37 | [37 · Ivory Coast](37.md) | 2042 | group stage | home | 5-3-2 | 5-3-2 | 0–0 | 0–0 | 2–0 | 1 | 21 |
| 38 | [38 · Venezuela](38.md) | 2042 | group stage | away | 5-4-1 | 5-4-1 | 1–0 | 1–0 | 1–4 | 1 | 23 |
| 39 | [39 · Sweden](39.md) | 2042 | group stage | away | High right | 4-5-1 | 0–1 | 1–2 | 1–5 | 1 | 28 |

04   /   Competition record

## Results in context

| Cycle ending | Competition | Played | W / D / L | For | Against |
| --- | --- | --- | --- | --- | --- |
| 2040 | friendly | 12 | 4 / 3 / 5 | 17 | 17 |
| 2040 | group stage | 3 | 0 / 1 / 2 | 3 | 6 |
| 2040 | qualifying | 6 | 3 / 3 / 0 | 7 | 2 |
| 2042 | friendly | 9 | 3 / 4 / 2 | 14 | 12 |
| 2042 | group stage | 3 | 1 / 1 / 1 | 2 | 2 |
| 2042 | qualifying | 6 | 4 / 1 / 1 | 9 | 2 |

European qualifying ended on nine points from six games. Italy faced three different problems in the finals. Portugal created eight shots, Wales punished a thin bench for the chosen shape and Germany scored four times before the first scheduled review. Wales and Portugal finished on four points each, Germany on three and Italy on one.

Game history · 2039/40 EC — group stage · 2041/42 WC — group stage.

**History after fixture 18**

![History after fixture 18](shots/18-history.png)

**History after fixture 36**

![History after fixture 36](shots/36-history.png)

**Prior desk before final advance**

![Prior desk before final advance](shots/40-desk.png)

**Last desk**

![Last desk](shots/final.png)

**Full career history**

![Full career history](shots/40-history.png)

05   /   Method

## How the trainer chose

Goal2 32d041db · goal2-arena d85dda0 · desktop kit 0b2e8acc. The 2040 checkpoint matches the end of report three. The trainer used the game worker, read-only opposition pages, game decisions and native desk actions. It did not control individual movement during open play. The minute adapter retains the clock from pitch ticks. No game rules were changed.

Each image is an offscreen render of the game’s Qt interface. Desk and squad screens use actual checkpoints. The two scoreboards use logged statistics and scorers, shortened titles and standard interval clocks. Stoppage screens show the recorded worker preview before the indicated action. The first opponent review may differ from the opening settings. The Wales alternative is from a copy. Game screens list the home team first. Use player IDs because display names can repeat and a new player can appear after the prior desk.

### First, choose a squad and compare shapes

At the desk look for a same-post upgrade on a reserve of at least nine role points. Require energy 11 or higher, excluding injured and suspended players. Commit one best move if legal. Recheck the pool at match preview. A refusal confines selection to the twenty. At the final desk before a tournament this still falls short of a full squad review.

Score the skills below in order at 50%, 30% and 20%. Multiply the weighted sum by 70/24. Add up to 20 for energy and 10 for fitness. Deduct 10 below seven energy, 12 outside club position, 12 for a mismatched single foot on a flank and 200 for mixing keeper and outfield duties. Add four for an incumbent in selection, plus six in friendlies for age 23 or below, fewer than ten caps and energy at least 11. Fill the posts in order. The formation comparison uses the unbonused mean.

| Role | Skills in descending weight |
| --- | --- |
| GK | Keeping, kicking, control |
| SW / DM | Marking, tackling, passing |
| CB | Tackling, marking, heading |
| LB / RB | Tackling, crossing, marking |
| CM | Passing, control, tackling |
| LM / RM | Crossing, passing, dribbling |
| AM | Passing, control, shooting |
| LW / RW | Crossing, dribbling, feinting |
| CF | Heading, shooting, control |
| ST | Shooting, control, dribbling |

Evaluate 14 templates. Score every candidate XI against the same opposition. Add the marking fit divided by 18, deduct seven per uncovered priority target, and favour the defensive line appropriate to the opposing front and passing route. Reward a spare defender against direct play, attacking midfield against man marking and an asymmetric overload against zone. Side preference compares tackling plus marking, with a penalty for low energy from fixture 5. The two highest-rated full-backs on opposite sides determine the comparison. When a role is absent the default rating of 15 can overstate an opening.

Bench selection still follows a fixed order of keeper, centre-back, both full-backs, holder, both wide midfielders, centre-forward and striker. The trainer chooses the captain by leadership, then energy and caps. It ranks corners by crossing, penalties by penalties, free kicks by shooting and goal kicks by kicking, with passing breaking ties.

### Then assign targets

For each XI the solver finds the highest-scoring set of distinct pairs. Rewards include role alignment, threat, marking, tackling, energy and keeping an existing assignment. A caution reduces the score. Central attackers are the highest priority to cover. Midfielders can be assigned a forward when the available defenders are insufficient. A nominal winger counts as a midfielder in this game. The policy leaves centre-forwards and strikers free, but may use attacking midfielders and wingers.

Play long and quick against stand ground or a full-pitch press. Also try this if they push forward with weaker central heading. Otherwise start short. Release quickly against hard tackling. Stay half pitch against the trap, quick distribution or direct passes. Hold depth while protecting a lead. Keep man marking active throughout this policy. Individual flank instructions can override team positioning. A flank preference is a score adjustment, not an order to pass to that side.

### Review the match

Check at 30, the interval, 62 and 76, on game prompts and after goals, cards, substitutions or injuries. Re-read all eight opposition switches. If level or behind, reconsider the attack with no attempts against two or more from 30, or from 60 after a 30-minute gap between observed shot increases. Chase from the interval or earlier when two down. Normally protect from 60 when ahead. A one-goal lead under pressure postpones protection until 80. The reason column records the broad decision state. Use the actual switch and readback columns to see the action.

Refresh a natural outfield post from minute 40 for an energy gain of three when energy is at most eight, or two if booked. Reserve the last change until 82, or 86 in knockout games, unless injured. Revisit roles after changes. Recalculate marking at settled reviews and send one edit at a time. Through match four some unverified first pairs delayed other edits. From match five, retry at a fresh pause and consider other pairs while waiting. The revision also added scoring for dribblers against light tackling and shooters against weaker keepers.

For qualifiers after at least three games the policy guards a points lead and presses otherwise. In the finals it presses after two group games on fewer than three points. It does not compute every tie-break, playoff route or second-place scenario. Tactical changes are logged at the first observation. Multiple reviews within a minute are not independent samples.

### Next checks

1. Use the actual bench to compare a fresh second forward with a tired midfielder. Include this contingency before locking a squad.
2. Review a pairing after repeated goals or sustained opposition chances, and compare the other centre-back, a sweeper or a deeper screen. Do not assign blame from a goal alone.
3. Separate the effects of man marking, custom targets and formation choice. Compare zone, automatic marking, single marks and full coverage at fixed XI first. Then permit formation changes. Test direct and quick passing separately against both defensive settings, and half versus full pitch with and without a trap. Start from independent careers, keep the current static runner as control and report progression separately from qualifiers and friendlies. No large experiment was run here.

## Evidence guide

[Prompt for the next One-Nil season](One-Nil-prompt.md)

The eight bits in each mask start at one for positioning, then possession, passing, tackling, defence system, protection, offside and marking. A set bit means push forward, quick pass, long passes, hard tackling, full pitch, stand ground, offside trap or man to man, respectively. Use matchups.csv to read the words. A target value of 0 releases a named mark. An empty value is unconfirmed. Stop 0 in conceded.csv means the opening lineup. Live gaps are momentary observations and include the time taken to make an edit.

The player, event and substitution files use the desktop display names. For original names and player IDs see each fixture’s logs and name map. Decision numbers are local to the worker. Use both fixture and decision number. Player posts run from 0 to 13 in order of GK, SW, CB, LB, RB, DM, CM, LM, RM, AM, LW, RW, CF and ST. Changes in rotation describe the starting eleven. Permissions count new faces relative to the squad at the preview.

[Continuity checks](verification.json) · [Final history](shots/40-history.png) · [Next desk](shots/final.png) · [End of cycle](logs/40.jsonl)
