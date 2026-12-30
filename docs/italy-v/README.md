# Italy V · Who takes the next run?

<!-- sporting-summary -->

## Sporting summary

**Italy missed Euro 2044 by one point. Greece won the qualifying group.**

### 2044 European Championship

**Qualifying** · Second with 7 points (3–1–2). Italy did not reach the finals. Greece earned eight points, Scotland six and Turkey three.

**Friendlies** · 4–6–5 in 15 games.

Records show wins–draws–losses. Scores list Italy first. A win earns two points.

<!-- end-sporting-summary -->

[Issue #1](https://github.com/diegoami/goal2-arena/issues/1) · [First cycle](../italy) · [Second cycle](../italy-ii) · [Third cycle](../italy-iii) · [Report IV](../italy-iv) · [Interactive journal](https://github.com/diegoami/goal2-arena/raw/refs/heads/walkthrough/italy-2044/docs/italy-v/Italy.html) · [Match log](#match-log) · [Trainer source and tests](trainer) · [Screenshots](shots)

**21 matches · 687 decision stops · 75 substitutions · 4 Italian injuries**

Read [the immediate switch against Belgium](01.md), [a hold against R.C.S](03.md) and [the two Kola goals against Albania](05.md). Compare [the old and new decisions on identical views](reassess.csv).

**Tactical evidence** · [Opponent and Italy settings](matchups.csv) · [14 formation scores per game](templates.csv) · [Opening assignments](pairs.csv) · [Opponent switches](opponent-changes.csv) · [Coverage by stop](live-coverage.csv) · [Live marking requests and confirmations](mark-checks.csv) · [Most recent observation before conceding](conceded.csv)

**Career evidence** · [Results](results.csv) · [Every decision](decisions.csv) · [Squad exchanges](desk.csv) · [Permissions](permissions.csv) · [Player pool](players.csv) · [Rotation](rotation.csv) · [Captains](captains.csv) · [Restarts](restarts.csv) · [Review statistics](reviews.csv) · [Substitutions](substitutions.csv) · [Wait for the bench](windows.csv) · [Events](events.csv) · [Six scouting snapshots](scouting.csv) · [Younger players](youth.csv) · [Raw logs](logs)

01   /   Decision coverage

## Should Italy change the marker after conceding?

Last time, Sweden’s Ekstrom scored twice against the same named marker. This year Italy reconsidered the assignment after a goal. I checked every recorded recommendation against the same stopped screen with the new penalty removed.

In 5 of 24 reviews the penalty changed the preferred marker for the scorer. In 18 reviews the trainer preferred the same named assignment. The own-goal review had no opposing target.

The trainer continued the same career to 184 managed fixtures. The ledger records proposals separately from instructions and subsequent observations. It cannot say how the alternative would have played out.

Italy finished second in European qualifying, behind Greece on eight points and ahead of Scotland on six. Italy took seven points from six fixtures and missed the finals. The 15 friendlies yielded four wins, six draws and five defeats. Italy were outshot 63–33 in those games. The manager kept the job and reached the 2046 World Cup qualifying desk.

### What the game confirmed

| Question | Observed | Interpretation |
| --- | --- | --- |
| Did Italy follow the proposed counters? | 8 stand-ground opponents met long and quick passing. 19 traps met half pitch. 8 matches had both signals. | These counts describe the kickoff. They overlap. |
| Did the opponent change tactics? | 23 transitions in the visible switches over 12 fixtures. | One transition may change several settings. Only changes visible at reviews are counted. |
| Did the shape adapt? | 7 of 14 templates used. 4 different line counts. | The game counts wingers in midfield, so compare posts as well as formation labels. |
| Was coverage complete? | 159 of 159 targeted outfield positions explicitly marked at kickoff. | Targets exclude opposing keepers, central defenders and sweepers. Italian strikers and centre-forwards stayed free. |
| Did live edits persist? | 117 instructions including releases. 113 confirmed at once, 4 first seen later, 0 never confirmed. | A later match to the requested instruction may follow a retry. The totals count requests, not distinct players. |
| Was the scorer marked? | 23 of 24 goals against had a named pairing at the previous observation. | This is a snapshot before the goal. The game does not establish whether the defender tracked the run or caused the goal. |

### What each counter met

These are overlapping sets of fixtures classified by the opponent’s opening instructions. Shots and goals below are totals, Italy first. Each opponent can change tactics mid-match. None of these rows isolates the effect of one setting.

| Opponent opens | Games | Italy long + quick | Italy half pitch | Shots | Goals | First example |
| --- | --- | --- | --- | --- | --- | --- |
| Stand ground | 8 | 8 | 8 | 20–32 | 14–9 | [01 · Belgium](01.md) |
| Sag back | 13 | 7 | 13 | 37–49 | 9–15 | [02 · Greece](02.md) |
| Offside trap | 19 | 13 | 19 | 53–77 | 23–21 | [01 · Belgium](01.md) |
| Play safe | 2 | 2 | 2 | 4–4 | 0–3 | [08 · Yugoslavia](08.md) |
| Full pitch | 9 | 9 | 9 | 25–41 | 12–11 | [01 · Belgium](01.md) |
| Half pitch | 12 | 6 | 12 | 32–40 | 11–13 | [06 · Turkey](06.md) |
| Go in hard | 14 | 9 | 14 | 39–42 | 10–16 | [01 · Belgium](01.md) |
| Avoid injury | 7 | 6 | 7 | 18–39 | 13–8 | [03 · R.C.S](03.md) |
| Man to man | 15 | 11 | 15 | 34–67 | 16–20 | [01 · Belgium](01.md) |
| Zone | 6 | 4 | 6 | 23–14 | 7–4 | [02 · Greece](02.md) |
| Quick pass | 13 | 10 | 13 | 31–54 | 16–14 | [01 · Belgium](01.md) |
| Keep ball | 8 | 5 | 8 | 26–27 | 7–10 | [02 · Greece](02.md) |
| Long passes | 14 | 11 | 14 | 40–53 | 17–15 | [01 · Belgium](01.md) |
| Short passes | 7 | 4 | 7 | 17–28 | 6–9 | [04 · Poland](04.md) |
| Push forward | 11 | 10 | 11 | 24–53 | 13–14 | [03 · R.C.S](03.md) |
| Stay back | 10 | 5 | 10 | 33–28 | 10–10 | [01 · Belgium](01.md) |

### Competitive fixtures

| Game | Their mask | Our mask | Shape | Table objective | Shots | Score |
| --- | --- | --- | --- | --- | --- | --- |
| [02 · Greece](02.md) | 92 | 134 | Left overload | balanced | 7–0 | 0–0 |
| [06 · Turkey](06.md) | 200 | 163 | 4-4-2 | balanced | 2–1 | 0–1 |
| [09 · Scotland](09.md) | 78 | 131 | 5-4-1 | balanced | 4–1 | 1–0 |
| [10 · Greece](10.md) | 92 | 135 | 4-4-2 | press | 5–1 | 1–0 |
| [11 · Scotland](11.md) | 78 | 131 | High right | press | 2–4 | 0–2 |
| [12 · Turkey](12.md) | 200 | 163 | 4-4-2 | press | 4–11 | 3–2 |

One career provides no reliable estimate of a tactical advantage. There was no randomized control. Selection, opponent strength and match situations all changed. The evidence supports claims about legal decisions and their readbacks.

02   /   Film room

## Decisions worth challenging

### When an assignment survives a goal

A goal triggers a review. The pairing visible before it loses eight points in the assignment score, rising to 22 after two goals involving that same pair. These are exploratory weights. The solver can retain a strong match when the alternatives would break cover elsewhere. The penalty expires at full time. Scorers without an observed marker receive no pairing penalty.

At the first settled marking review, hold the available players, positions, fatigue, bookings and existing assignments fixed. Recompute the map twice. The first calculation removes all goal penalties. The second must reproduce the recorded choice. A later sighting can follow a retry. An own goal can trigger a review with no opposing target. It incurs no penalty. The scorer may leave before another review. The comparison tests a decision, not an outcome.

| Match | Goal | Scorer | Before goal | At review | No penalty | Preferred | Changed by rule | Next sighting (stop) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [01 · Belgium](01.md) | 15 | N Cz'atynski | F Lombardi | F Lombardi | F Lombardi | L De Luca | Yes | 13 |
| [03 · R.C.S](03.md) | 93 | B Volkov | F Caruso | F Caruso | F Caruso | F Caruso | No | 99 |
| [04 · Poland](04.md) | 28 | D Kosecki | P Monti | P Monti | P Monti | P Monti | No | 111 |
| [04 · Poland](04.md) | 48 | K Strejlau | L Grassi | L Grassi | L Grassi | L Grassi | No | 118 |
| [05 · Albania](05.md) | 86 | W Kola | B Valentini | B Valentini | B Valentini | B Valentini | No | 170 |
| [05 · Albania](05.md) | 90 | W Kola | B Valentini | B Valentini | B Valentini | F Caruso | Yes | 173 |
| [06 · Turkey](06.md) | 78 | J Feyyaz | F Caruso | F Caruso | F Caruso | F Caruso | No | — |
| [07 · Spain](07.md) | 7 | L Sala (OG) | — | — | — | — | No | — |
| [08 · Yugoslavia](08.md) | 87 | K Pancev | L De Luca | L De Luca | L De Luca | L De Luca | No | 262 |
| [11 · Scotland](11.md) | 26 | M Ferguson | L De Luca | L De Luca | L De Luca | L De Luca | No | 321 |
| [11 · Scotland](11.md) | 69 | V McCoist | L De Luca | L De Luca | L De Luca | L De Luca | No | 333 |
| [12 · Turkey](12.md) | 11 | J Feyyaz | F Caruso | F Caruso | F Caruso | F Caruso | No | 345 |
| [12 · Turkey](12.md) | 89 | M Bulent | M Ferraro | M Ferraro | M Ferraro | M Ferraro | No | 366 |
| [13 · Sweden](13.md) | 20 | L Dahlin | F Caruso | F Caruso | F Caruso | P Monti | Yes | 379 |
| [13 · Sweden](13.md) | 49 | D Rehn | S Rossi | S Rossi | S Rossi | S Rossi | No | 390 |
| [16 · Iceland](16.md) | 11 | K Gudmansson | F Caruso | F Caruso | F Caruso | F Caruso | No | 488 |
| [16 · Iceland](16.md) | 25 | R Sverisson | G Cattaneo | G Cattaneo | G Cattaneo | G Cattaneo | No | 491 |
| [17 · Poland](17.md) | 40 | D Kosecki | F Caruso | F Caruso | F Caruso | F Caruso | No | 527 |
| [18 · Switzerland](18.md) | 16 | J Turkyilmaz | F Farina | F Farina | F Farina | F Farina | No | 559 |
| [18 · Switzerland](18.md) | 21 | J Turkyilmaz | F Farina | F Farina | F Farina | C Colombo | Yes | 561 |
| [18 · Switzerland](18.md) | 34 | S Piffaretti | G Cattaneo | G Cattaneo | G Cattaneo | G Cattaneo | No | 567 |
| [21 · England](21.md) | 7 | D Wright | F Caruso | F Caruso | F Caruso | F Caruso | No | 650 |
| [21 · England](21.md) | 77 | Shearer | F Caruso | F Caruso | F Caruso | F Caruso | No | 666 |
| [21 · England](21.md) | 81 | Shearer | F Caruso | F Caruso | F Caruso | F Farina | Yes | 680 |

### Two legitimate answers

Against [01 · Belgium](01.md), Belgium had ten men. After Cz’atynski scored the solver preferred De Luca over Lombardi. Stop 13 confirmed the new target. In [03 · R.C.S](03.md) the same rule left Caruso with Volkov in stoppage time. The original solver also chose Caruso. With seconds left and Italy ahead, a change for its own sake would have been hard to justify.

**Belgium · De Luca before the instruction**

![Belgium · De Luca before the instruction](shots/01-choice-12-2894.png)

**Belgium · next check**

![Belgium · next check](shots/01-observed-13-2894.png)

### Why a 5–2 win needs scrutiny

Albania outshot Italy 8–6. After Kola scored at 86, the penalty left Valentini as his preferred marker. Kola scored again at 90. Without the penalty the trainer still preferred Valentini. With the larger penalty it moved Caruso onto Kola and Valentini onto player 20. Both instructions appeared in the two following views. Waiting for two goals left almost no time to benefit. The next policy should look for signs before a second goal.

### Why change shape against the same Greek instructions?

In match 2 a left overload beat 4-4-2 by 110.72 to 107.92. Against the same eight switches in match 10, Italy trailed Greece by a point. The trainer added three points to templates with a centre-forward. The 4-4-2 scored 112.20 against 111.67 for the overload. Remove just that bonus and the order reverses. The new shape won 1–0 with five shots. The earlier one drew 0–0 with seven. This explains the choice without treating the result as proof.

### The blind spot between fixtures

Turkey’s Feyyaz scored at 78 in match 6 and at 11 in match 12. Caruso was his last observed marker both times. The policy forgets past pairings at full time. Before a return leg, compare another centre-back and review who supplies the striker. Avoid an automatic demotion on two observations.

The reverse occurred in match 11. Scotland scored through two different players. De Luca was the last observed marker for both after a change of assignment at the interval. Two different pairs each received the smaller penalty. Check the defender’s energy, role and support as well as the individual matchups.

### Sweden again, this time with Dahlin

In the 2042 finals Ekstrom scored twice. This time Sweden started Dahlin, who scored at 20. Both calculations saw the same players at 21. The new policy alone favoured moving Monti onto him. Stop 379 shows the change. Sweden scored again through Rehn. A rule for one pairing leaves the other routes to goal open.

### A reason to keep one substitution

Against France, four changes at 71 left one reserve change available. Italy used it when a striker was injured at 92. The same conservatism deserves scrutiny when the attack has stalled, as it did against Poland.

In the later friendly with Turkey, Colombo started on Feyyaz and Italy kept a clean sheet. The trainer made that choice from the current lineup. It had no memory of the earlier goals. Turkey managed one shot in the first qualifier, eleven in the second and two in the friendly. Comparing just the three results would miss those differences.

### Selection outside the current squad

Against Eire, twenty-year-old S Rizzi had no caps and full energy. The trainer brought him in from the pool. He led the base striker rankings by only 0.29 and the first five candidates all qualified for the friendly youth bonus. His three goals from Italy’s three shots are a reason to consider him again, with no assurance of similar finishing next time.

### How early must the trainer ask for a change?

Italy requested the bench 30 times during play. In 28 cases the next relevant screen gave an opportunity. The delay reached 18 game minutes. 5 waits lasted ten minutes or more. A request can still be outstanding when play ends.

Against Iceland Italy asked at 72 when two down. All five replacements had to wait until 90. Against Poland in the first friendly the trainer waited until 76 to ask and got the bench at 77. These failures have different remedies. Review attacking options before the fatigue threshold and account for the delay before the next stoppage.

| Match | Asked | Next screen | Minute | Wait | First later change |
| --- | --- | --- | --- | --- | --- |
| [01 · Belgium](01.md) | 62 | substitution opportunity | 64 | 2 | 64 |
| [01 · Belgium](01.md) | 76 | substitution opportunity | 81 | 5 | 81 |
| [02 · Greece](02.md) | 74 | substitution opportunity | 84 | 10 | 84 |
| [03 · R.C.S](03.md) | 62 | substitution opportunity | 65 | 3 | 65 |
| [03 · R.C.S](03.md) | 73 | substitution opportunity | 74 | 1 | 74 |
| [03 · R.C.S](03.md) | 94 | substitution opportunity | 94 | 0 | 94 |
| [04 · Poland](04.md) | 76 | substitution opportunity | 77 | 1 | 77 |
| [05 · Albania](05.md) | 65 | substitution opportunity | 66 | 1 | 66 |
| [05 · Albania](05.md) | 86 | substitution opportunity | 86 | 0 | 86 |
| [07 · Spain](07.md) | 76 | substitution opportunity | 81 | 5 | 81 |
| [08 · Yugoslavia](08.md) | 68 | substitution opportunity | 68 | 0 | 68 |
| [08 · Yugoslavia](08.md) | 87 | substitution opportunity | 88 | 1 | 88 |
| [09 · Scotland](09.md) | 76 | substitution opportunity | 76 | 0 | 76 |
| [09 · Scotland](09.md) | 89 | post match | 93 | — | — |
| [10 · Greece](10.md) | 43 | substitution opportunity | 44 | 1 | 44 |
| [12 · Turkey](12.md) | 89 | substitution opportunity | 90 | 1 | 90 |
| [13 · Sweden](13.md) | 55 | substitution opportunity | 55 | 0 | 55 |
| [13 · Sweden](13.md) | 73 | substitution opportunity | 88 | 15 | 88 |
| [14 · France](14.md) | 66 | substitution opportunity | 71 | 5 | 71 |
| [15 · Turkey](15.md) | 62 | substitution opportunity | 79 | 17 | 79 |
| [15 · Turkey](15.md) | 90 | post match | 91 | — | — |
| [16 · Iceland](16.md) | 72 | substitution opportunity | 90 | 18 | 90 |
| [17 · Poland](17.md) | 41 | substitution opportunity | 41 | 0 | 41 |
| [17 · Poland](17.md) | 76 | substitution opportunity | 86 | 10 | 86 |
| [18 · Switzerland](18.md) | 76 | substitution opportunity | 78 | 2 | 78 |
| [19 · R.C.S](19.md) | 59 | substitution opportunity | 60 | 1 | 60 |
| [19 · R.C.S](19.md) | 76 | substitution opportunity | 79 | 3 | 79 |
| [20 · Eire](20.md) | 76 | substitution opportunity | 81 | 5 | 81 |
| [21 · England](21.md) | 76 | substitution opportunity | 79 | 3 | 79 |
| [21 · England](21.md) | 88 | substitution opportunity | 88 | 0 | 88 |

### Marking checks by decision screen

| Context | Requested | Immediate | Later only | Unconfirmed |
| --- | --- | --- | --- | --- |
| half time | 6 | 5 | 1 | 0 |
| pause | 62 | 62 | 0 | 0 |
| substitution | 49 | 46 | 3 | 0 |

03   /   Select a fixture

## Match log

Italy first throughout the written log. Screens use the game’s fixture order. Venue labels follow the desk. Select a match to see the choices. Select a screenshot to enlarge it.

| No. | Opponent | Year | Type | Venue | Intent | Lines | Half | Full | Shots | Subs | Stops |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | [01 · Belgium](01.md) | 2044 | friendly | home | Diamond | 4-4-2 | 1–1 | 1–1 | 2–2 | 4 | 36 |
| 02 | [02 · Greece](02.md) | 2044 | qualifying | away | Left overload | 4-5-1 | 0–0 | 0–0 | 7–0 | 2 | 24 |
| 03 | [03 · R.C.S](03.md) | 2044 | friendly | away | 4-2-4 | 4-4-2 | 2–0 | 2–1 | 2–6 | 5 | 42 |
| 04 | [04 · Poland](04.md) | 2044 | friendly | away | Diamond | 4-4-2 | 0–1 | 0–2 | 0–5 | 4 | 32 |
| 05 | [05 · Albania](05.md) | 2044 | friendly | home | 4-4-2 | 4-4-2 | 2–0 | 5–2 | 6–8 | 5 | 41 |
| 06 | [06 · Turkey](06.md) | 2044 | qualifying | away | 4-4-2 | 4-4-2 | 0–0 | 0–1 | 2–1 | 1 | 21 |
| 07 | [07 · Spain](07.md) | 2044 | friendly | home | 5-4-1 | 5-4-1 | 1–1 | 1–1 | 2–6 | 4 | 37 |
| 08 | [08 · Yugoslavia](08.md) | 2044 | friendly | away | High right | 4-5-1 | 0–0 | 0–1 | 1–1 | 5 | 32 |
| 09 | [09 · Scotland](09.md) | 2044 | qualifying | home | 5-4-1 | 5-4-1 | 1–0 | 1–0 | 4–1 | 1 | 25 |
| 10 | [10 · Greece](10.md) | 2044 | qualifying | home | 4-4-2 | 4-4-2 | 1–0 | 1–0 | 5–1 | 1 | 23 |
| 11 | [11 · Scotland](11.md) | 2044 | qualifying | away | High right | 4-5-1 | 0–1 | 0–2 | 2–4 | 1 | 23 |
| 12 | [12 · Turkey](12.md) | 2044 | qualifying | home | 4-4-2 | 4-4-2 | 2–1 | 3–2 | 4–11 | 2 | 34 |
| 13 | [13 · Sweden](13.md) | 2044 | friendly | away | High right | 4-5-1 | 0–1 | 2–2 | 2–6 | 5 | 46 |
| 14 | [14 · France](14.md) | 2044 | friendly | home | Diamond | 4-4-2 | 0–0 | 0–0 | 2–2 | 5 | 35 |
| 15 | [15 · Turkey](15.md) | 2044 | friendly | away | 4-4-2 | 4-4-2 | 1–0 | 2–0 | 3–2 | 4 | 30 |
| 16 | [16 · Iceland](16.md) | 2044 | friendly | home | 4-2-4 | 4-4-2 | 0–2 | 0–2 | 3–3 | 5 | 35 |
| 17 | [17 · Poland](17.md) | 2044 | friendly | away | Diamond | 4-4-2 | 0–1 | 1–1 | 3–1 | 5 | 34 |
| 18 | [18 · Switzerland](18.md) | 2044 | friendly | home | 4-4-2 | 4-4-2 | 0–3 | 0–3 | 3–6 | 3 | 32 |
| 19 | [19 · R.C.S](19.md) | 2044 | friendly | away | 4-4-2 | 4-4-2 | 0–0 | 0–0 | 0–8 | 4 | 35 |
| 20 | [20 · Eire](20.md) | 2044 | friendly | home | High right | 4-5-1 | 2–0 | 3–0 | 3–2 | 4 | 24 |
| 21 | [21 · England](21.md) | 2044 | friendly | home | 5-3-2 | 5-3-2 | 0–1 | 1–3 | 1–5 | 5 | 46 |

04   /   Competition record

## Results in context

| Cycle ending | Competition | Played | W / D / L | For | Against |
| --- | --- | --- | --- | --- | --- |
| 2044 | friendly | 15 | 4 / 6 / 5 | 18 | 19 |
| 2044 | qualifying | 6 | 3 / 1 / 2 | 5 | 5 |

Game history · 2043/44 EC — qualifying.

**History after fixture 18**

![History after fixture 18](shots/18-history.png)

**Prior desk before final advance**

![Prior desk before final advance](shots/22-desk.png)

**Last desk**

![Last desk](shots/final.png)

**Full career history**

![Full career history](shots/22-history.png)

05   /   Method

## How the trainer chose

Goal2 32d041db · goal2-arena d85dda0 · desktop kit 0b2e8acc. The 2044 checkpoint matches the end of report four. The trainer used the game worker, read-only opposition pages, game decisions and native desk actions. It did not control individual movement during open play. The minute adapter retains the clock from pitch ticks. No game rules were changed.

Each image is an offscreen render of the game’s Qt interface. Desk and squad screens use actual checkpoints. The two scoreboards use logged statistics and scorers, shortened titles and standard interval clocks. Stoppage screens show the recorded worker preview before the indicated action. The first opponent review may differ from the opening settings. Screens use the game’s fixture order. Venue labels follow the desk. Use player IDs because display names can repeat and a new player can appear after the prior desk.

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

Refresh a natural outfield post from minute 40 for an energy gain of three when energy is at most eight, or two if booked. Reserve the last change until 82, or 86 in knockout games, unless injured. Revisit roles after changes. Recalculate marking at settled reviews and send one edit at a time. Retry at a fresh pause and consider other pairs while waiting.

For qualifiers after at least three games the policy guards a points lead and presses otherwise. In the finals it presses after two group games on fewer than three points. It does not compute every tie-break, playoff route or second-place scenario. Tactical changes are logged at the first observation. Multiple reviews within a minute are not independent samples.

### Next checks

Separate open play and restarts before penalising a marker. Review the supplier and alternative routes to goal. Track repeated attempts if the screen identifies the shooter. Compare fresh, legal bench options when a side creates nothing. Test the rule against unchanged management in multiple independent careers only after the full loop is reliable.

## Evidence guide

The reassessment log compares the same stopped view twice. Times are game minutes. Stop numbers identify the sequence of actions within a minute.

The eight bits in each mask start at one for positioning, then possession, passing, tackling, defence system, protection, offside and marking. A set bit means push forward, quick pass, long passes, hard tackling, full pitch, stand ground, offside trap or man to man, respectively. Use matchups.csv to read the words. A target value of 0 releases a named mark. An empty value is unconfirmed. Stop 0 in conceded.csv means the opening lineup. Live gaps are momentary observations and include the time taken to make an edit.

The player, event and substitution files use the desktop display names. For original names and player IDs see each fixture’s logs and name map. Decision numbers are local to the worker. Use both fixture and decision number. Player posts run from 0 to 13 in order of GK, SW, CB, LB, RB, DM, CM, LM, RM, AM, LW, RW, CF and ST. Changes in rotation describe the starting eleven. Permissions count new faces relative to the squad at the preview.

[Continuity checks](verification.json) · [Final history](shots/22-history.png) · [Next desk](shots/final.png) · [Season boundary](logs/22.jsonl)
