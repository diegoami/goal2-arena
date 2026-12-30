# Italy VI · When should Italy intervene?

<!-- sporting-summary -->

## Sporting summary

**Italy won their qualifying group, then finished third in their 2046 World Cup group and were eliminated before the round of 16.**

### 2046 World Cup

**Qualifying** · First with 9 points (4–1–1). Italy qualified ahead of Sweden (6), Norway (5) and Bulgaria (4).

**Finals group** · Third with two points, behind Portugal and Uruguay and ahead of North Korea. [Portugal 0–2](16.md), [Uruguay 0–0](17.md), [North Korea 1–1](18.md).

Italy took one shot in three finals matches and scored once.

**Friendlies** · 5–2–2 in 9 games.

Records show wins–draws–losses. Scores list Italy first. A win earns two points.

<!-- end-sporting-summary -->

[Issue #1](https://github.com/diegoami/goal2-arena/issues/1) · [First cycle](../italy) · [Second cycle](../italy-ii) · [Third cycle](../italy-iii) · [Report IV](../italy-iv) · [Report V](../italy-v) · [Interactive journal](https://github.com/diegoami/goal2-arena/raw/refs/heads/walkthrough/italy-2046/docs/italy-vi/Italy.html) · [Match log](#match-log) · [Trainer source and tests](trainer) · [Screenshots](shots)

**18 matches · 589 decision stops · 52 substitutions · 2 Italian injuries**

Start with [the defensive change at 31](03.md), [a striker switch with no further shots](04.md), [the Iceland rematch](05.md), [the Bulgaria winner](06.md) and [the early red card against Norway](10.md).

**New rules** · [Opponent history](opponents.csv) · [Seed notes](memory.json) · [Cross-assignment flags](defenders.csv) · [Interval bench comparisons](interval.csv) · [Requests and changes](initiatives.csv) · [After substitutions](impact.csv) · [Same-view comparisons](comparisons.csv) · [Scorer reviews](reassess.csv) · [Independent review prompt](Review-prompt.md)

**Tactical evidence** · [Opponent and Italy settings](matchups.csv) · [14 formation scores per game](templates.csv) · [Opening assignments](pairs.csv) · [Opponent switches](opponent-changes.csv) · [Coverage by stop](live-coverage.csv) · [Live marking requests and confirmations](mark-checks.csv) · [Most recent observation before conceding](conceded.csv)

**Career evidence** · [Results](results.csv) · [Every decision](decisions.csv) · [Squad exchanges](desk.csv) · [Permissions](permissions.csv) · [Player pool](players.csv) · [Rotation](rotation.csv) · [Captains](captains.csv) · [Restarts](restarts.csv) · [Review statistics](reviews.csv) · [Substitutions](substitutions.csv) · [Wait for the bench](windows.csv) · [Events](events.csv) · [Seven scouting snapshots](scouting.csv) · [Younger players](youth.csv) · [Raw logs](logs)

01   /   Decision coverage

## What changed with a longer memory and an earlier bench?

Italy continued straight from the 2044 European campaign to 202 career matches. The trainer could read past encounters, bring on fresh attackers before the usual fatigue threshold and review defenders across multiple assignments.

There were previous meetings for 11 opponents counted by fixture. On the same starting XI, memory changed the opening map in 1 games. The new rules selected 8 attacking changes and 1 replacements after goals by different opponents. The existing fatigue or injury rules could sometimes select the same players.

The evidence below separates the chosen policy, the action the game accepted and the subsequent result. No completed fixture was retried. One campaign cannot tell us whether the changes improved Italy’s odds.

Italy topped World Cup qualifying on nine points from six games, then lost 0–2 to Portugal, drew 0–0 with Uruguay and drew 1–1 with North Korea. Italy exited the group with two points. The defining number is one Italian shot in three finals games. The manager kept the job and reached the 2048 European qualifying desk.

### The finals bench problem began before Portugal

In the Hungary friendly Montanari started, Sala came on at 78 and Rinaldi at 87. All three finished on the pitch. The final desk exchange before Portugal changed a full-back. At the Portugal preview, outside picks were already locked. The three attacking reserves were all less fresh than the players on the pitch. The sequence identifies a preparation problem. These observations cannot establish how the game assigned the energy drop or whether resting those players would have prevented it.

The following readings come from the first interval screen in each match. Against Portugal, Cattaneo and Grasso were on 10, Bruno on 10 and Mancini on 11. All four natural comparisons failed the energy rule and the score threshold. A full-back at 14 would have needed a different role or a reshuffle. Against Uruguay and North Korea the game refused the proposed Rinaldi exchange. Italy had two changes available at half-time against Portugal. It made no attacking change in any finals match.

| Interval | Montanari AM | Rinaldi CF | Sala ST | Italy shots at FT |
| --- | --- | --- | --- | --- |
| [15 · Hungary](15.md) | 10 | 14 | 12 | 5 |
| [16 · Portugal](16.md) | 5 | 4 | 5 | 0 |
| [17 · Uruguay](17.md) | 5 | 4 | 5 | 0 |
| [18 · North Korea](18.md) | 5 | 4 | 6 | 1 |

**Hungary · last friendly at the interval**

![Hungary · last friendly at the interval](shots/15-interval-487-2575.png)

**Portugal · interval bench**

![Portugal · interval bench](shots/16-interval-536-2575.png)

**First priority for the next campaign.** At the last unlocked selection compare the full squad with likely substitutes in their actual posts. Check a scenario with the first choice tired and one more with a booking or injury. When no fresh forward is available, test a legal reshuffle using a second role. Review the feeder and the passing route when a striker change fails to create chances.

At the 15 reviews after goals, the new policy and the previous one preferred the same marker for the scorer in every case, including one with no target. This does not capture earlier selection changes or a decision to replace a defender.

### What the game confirmed

| Question | Observed | Interpretation |
| --- | --- | --- |
| Did Italy follow the proposed counters? | 6 stand-ground opponents met long and quick passing. 11 traps met half pitch. 5 matches had both signals. | These counts describe the kickoff. They overlap. |
| Did the opponent change tactics? | 9 transitions in the visible switches over 6 fixtures. | One transition may change several settings. Only changes visible at reviews are counted. |
| Did the shape adapt? | 8 of 14 templates used. 3 different line counts. | The game counts wingers in midfield, so compare posts as well as formation labels. |
| Was coverage complete? | 136 of 136 targeted outfield positions explicitly marked at kickoff. | Targets exclude opposing keepers, central defenders and sweepers. Italian strikers and centre-forwards stayed free. |
| Did live edits persist? | 93 instructions including releases. 92 confirmed at once, 1 first seen later, 0 never confirmed. | A later match to the requested instruction may follow a retry. The totals count requests, not distinct players. |
| Was the scorer marked? | 14 of 15 goals against had a named pairing at the previous observation. | This is a snapshot before the goal. The game does not establish whether the defender tracked the run or caused the goal. |

### What each counter met

These are overlapping sets of fixtures classified by the opponent’s opening instructions. Shots and goals below are totals, Italy first. Each opponent can change tactics mid-match. None of these rows isolates the effect of one setting.

| Opponent opens | Games | Italy long + quick | Italy half pitch | Shots | Goals | First example |
| --- | --- | --- | --- | --- | --- | --- |
| Stand ground | 6 | 6 | 6 | 14–28 | 8–6 | [01 · Poland](01.md) |
| Sag back | 12 | 8 | 11 | 35–42 | 11–9 | [02 · Greece](02.md) |
| Offside trap | 11 | 9 | 11 | 30–50 | 13–10 | [01 · Poland](01.md) |
| Play safe | 7 | 5 | 6 | 19–20 | 6–5 | [04 · Norway](04.md) |
| Full pitch | 8 | 8 | 8 | 23–29 | 9–5 | [02 · Greece](02.md) |
| Half pitch | 10 | 6 | 9 | 26–41 | 10–10 | [01 · Poland](01.md) |
| Go in hard | 9 | 6 | 8 | 26–26 | 10–5 | [01 · Poland](01.md) |
| Avoid injury | 9 | 8 | 9 | 23–44 | 9–10 | [03 · R.C.S](03.md) |
| Man to man | 12 | 9 | 11 | 29–56 | 11–12 | [01 · Poland](01.md) |
| Zone | 6 | 5 | 6 | 20–14 | 8–3 | [02 · Greece](02.md) |
| Quick pass | 11 | 9 | 11 | 32–49 | 13–10 | [01 · Poland](01.md) |
| Keep ball | 7 | 5 | 6 | 17–21 | 6–5 | [02 · Greece](02.md) |
| Long passes | 13 | 12 | 13 | 38–62 | 14–15 | [02 · Greece](02.md) |
| Short passes | 5 | 2 | 4 | 11–8 | 5–0 | [01 · Poland](01.md) |
| Push forward | 9 | 7 | 9 | 23–48 | 8–11 | [03 · R.C.S](03.md) |
| Stay back | 9 | 7 | 8 | 26–22 | 11–4 | [01 · Poland](01.md) |

### Competitive fixtures

| Game | Their mask | Our mask | Shape | Table objective | Shots | Score |
| --- | --- | --- | --- | --- | --- | --- |
| [04 · Norway](04.md) | 141 | 134 | High right | balanced | 2–7 | 0–2 |
| [06 · Bulgaria](06.md) | 136 | 179 | 4-5-1 | balanced | 2–0 | 1–0 |
| [07 · Sweden](07.md) | 119 | 134 | High right | balanced | 4–4 | 2–1 |
| [08 · Sweden](08.md) | 118 | 134 | High right | guard | 2–5 | 1–0 |
| [09 · Bulgaria](09.md) | 136 | 130 | 4-5-1 | guard | 0–1 | 0–0 |
| [10 · Norway](10.md) | 141 | 134 | High right | guard | 2–4 | 1–0 |
| [16 · Portugal](16.md) | 247 | 134 | 4-4-2 | balanced | 0–8 | 0–2 |
| [17 · Uruguay](17.md) | 212 | 134 | 4-4-2 | balanced | 0–2 | 0–0 |
| [18 · North Korea](18.md) | 54 | 135 | 4-2-4 | press | 1–1 | 1–1 |

One career provides no reliable estimate of a tactical advantage. There was no randomized control. Selection, opponent strength and match situations all changed. The evidence supports claims about legal decisions and their readbacks.

02   /   Film room

## Decisions worth challenging

### Which past meetings mattered?

Start from the 60 completed matches in reports IV and V. Include new results as they happen. Read the last three meetings with this opponent. Match both players by card ID and card name. For each prior goal involving that assigned pair subtract six from its assignment score, ten for this campaign, capped at 15. A player missing from the XI cannot affect that XI’s map. The original card names can differ from the desktop aliases.

| Match | Earlier report / fixture | Matched pairs | In selected XI | Different map |
| --- | --- | --- | --- | --- |
| [01 · Poland](01.md) | 5/4 5/17 | 1 | 0 | No |
| [02 · Greece](02.md) | 4/9 5/2 5/10 | 0 | 0 | No |
| [03 · R.C.S](03.md) | 4/13 5/3 5/19 | 0 | 0 | No |
| [04 · Norway](04.md) | 4/14 | 0 | 0 | No |
| [05 · Iceland](05.md) | 5/16 | 2 | 2 | Yes |
| [06 · Bulgaria](06.md) | — | 0 | 0 | No |
| [07 · Sweden](07.md) | 4/39 5/13 | 2 | 1 | No |
| [08 · Sweden](08.md) | 4/39 5/13 6/7 | 1 | 1 | No |
| [09 · Bulgaria](09.md) | 6/6 | 0 | 0 | No |
| [10 · Norway](10.md) | 4/14 6/4 | 2 | 0 | No |
| [11 · Neth. Antilles](11.md) | — | 0 | 0 | No |
| [12 · Nepal](12.md) | — | 0 | 0 | No |
| [13 · Ecuador](13.md) | — | 0 | 0 | No |
| [14 · New Zealand](14.md) | — | 0 | 0 | No |
| [15 · Hungary](15.md) | — | 0 | 0 | No |
| [16 · Portugal](16.md) | 4/3 4/19 | 0 | 0 | No |
| [17 · Uruguay](17.md) | 4/32 | 0 | 0 | No |
| [18 · North Korea](18.md) | — | 0 | 0 | No |

### When should a fresh player come on?

Prioritise injuries. With at least two changes available, consider one early attacking change from minute 40 if two behind, from 45 if behind or when level with no shots, a 30-minute shot drought or a pressing table objective. Compare attacking midfielders, wingers and forwards to same-post reserves with at least as much energy. Require a role score difference plus 1.5 times the energy gain of at least −6. The role score includes starting condition. The energy comparison uses live readings. Recheck at the actual opportunity.

When the same marker appears before goals by different scorers, reduce his fit by 15 against advanced targets and four elsewhere for the rest of the match. Give a suitable replacement higher priority than the early attacking option. The map can still retain him when the alternative would be worse. A free player or an own goal creates no pair penalty.

| Fixture | Minute | Reason | Off | On | Energy | Italy lead | Shots |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [03 · R.C.S](03.md) | 31 | Cross-assignment cover | P Monti | G Gallo | 11 → 14 | -3 | 0 |
| [03 · R.C.S](03.md) | 46 | Early attacking change | G Mancini | S Rizzi | 10 → 14 | -3 | 0 |
| [04 · Norway](04.md) | 46 | Early attacking change | G Mancini | M Ferraro | 11 → 14 | 0 | 2 |
| [06 · Bulgaria](06.md) | 67 | Early attacking change | G Mancini | L Sala | 9 → 14 | 0 | 1 |
| [07 · Sweden](07.md) | 64 | Early attacking change | L Sala | M Ferraro | 9 → 14 | 0 | 2 |
| [09 · Bulgaria](09.md) | 46 | Early attacking change | G Mancini | L Sala | 10 → 14 | 0 | 0 |
| [12 · Nepal](12.md) | 78 | Early attacking change | L Sala | G Mancini | 8 → 14 | 0 | 1 |
| [14 · New Zealand](14.md) | 46 | Early attacking change | L Sala | G Mancini | 10 → 14 | 0 | 1 |
| [15 · Hungary](15.md) | 78 | Early attacking change | G Mancini | L Sala | 8 → 12 | 0 | 4 |

### After the change

Of 8 attacking changes, 6 involved a pair that did not satisfy the old condition threshold. There were no further Italian shots after 2. The incoming player scored in 5. This includes all remaining minutes and any later interventions. The lengths of these windows differ.

| Match | Min | On | Old condition met | Later shots ITA–opp | Sub scored at |
| --- | --- | --- | --- | --- | --- |
| [03 · R.C.S](03.md) | 31 | G Gallo | No | 2–3 | — |
| [03 · R.C.S](03.md) | 46 | S Rizzi | No | 2–2 | 64 |
| [04 · Norway](04.md) | 46 | M Ferraro | No | 0–6 | — |
| [06 · Bulgaria](06.md) | 67 | L Sala | No | 1–0 | 72 |
| [07 · Sweden](07.md) | 64 | M Ferraro | No | 2–2 | 89 |
| [09 · Bulgaria](09.md) | 46 | L Sala | No | 0–0 | — |
| [12 · Nepal](12.md) | 78 | G Mancini | Yes | 1–1 | 90 |
| [14 · New Zealand](14.md) | 46 | G Mancini | No | 3–1 | — |
| [15 · Hungary](15.md) | 78 | L Sala | Yes | 1–1 | 80 |

The old condition test checks whether this pair met the injury, booking or energy threshold at the observed time. It does not predict whether the previous trainer would have reached this screen, opened the bench or preferred this player.

### Who should take the scorer?

Use the first settled marking review after a goal. Hold the available players, roles, energy, cards and active instructions fixed. Report V already discounted a pair by eight after one goal and 22 after two. Compare that rule to the new policy on the same view. This isolates a marker preference only. Earlier substitutions, other pairs and the match outcome are not replayed. A later sighting can follow a retry.

| Match | Goal | Scorer | Before goal | At review | Report V policy | Preferred | Changed by rule | Next sighting (stop) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [02 · Greece](02.md) | 71 | C Donis | S Costa | S Costa | S Costa | S Costa | No | 57 |
| [03 · R.C.S](03.md) | 6 | O Glonec | — | — | — | — | No | — |
| [03 · R.C.S](03.md) | 16 | H Skuhravy | P Monti | P Monti | S Costa | S Costa | No | 81 |
| [03 · R.C.S](03.md) | 30 | J Moravcik | P Monti | P Monti | P Monti | P Monti | No | 92 |
| [03 · R.C.S](03.md) | 60 | H Skuhravy | S Costa | S Costa | S Costa | S Costa | No | 99 |
| [04 · Norway](04.md) | 58 | G Sorloth | S Costa | S Costa | G Gallo | G Gallo | No | 124 |
| [04 · Norway](04.md) | 67 | G Sorloth | G Gallo | G Gallo | G Gallo | G Gallo | No | 131 |
| [05 · Iceland](05.md) | 71 | L Bjarnasson | S Rossi | S Rossi | S Rossi | S Rossi | No | 160 |
| [05 · Iceland](05.md) | 80 | R Sverisson | G Cattaneo | G Cattaneo | F Caruso | F Caruso | No | 174 |
| [07 · Sweden](07.md) | 32 | R Nilsson | G Pellegrino | G Pellegrino | G Pellegrino | G Pellegrino | No | 222 |
| [15 · Hungary](15.md) | 39 | O Fischer | P Monti | P Monti | P Monti | P Monti | No | 486 |
| [15 · Hungary](15.md) | 86 | O Fischer | G Gallo | G Gallo | G Gallo | G Gallo | No | 518 |
| [16 · Portugal](16.md) | 3 | T Xavier | G Gallo | G Gallo | G Gallo | G Gallo | No | 530 |
| [16 · Portugal](16.md) | 49 | K Futre | P Monti | P Monti | G Gallo | G Gallo | No | 539 |
| [18 · North Korea](18.md) | 17 | W Yong Bin | P Monti | P Monti | P Monti | P Monti | No | 577 |

**Game 3 · Monti before the change**

![Game 3 · Monti before the change](shots/03-change-92-2699.png)

**Game 3 · Gallo enters**

![Game 3 · Gallo enters](shots/03-entered-93-3052.png)

**Game 3 · Mancini at the break**

![Game 3 · Mancini at the break](shots/03-change-95-2575.png)

**Game 3 · Rizzi enters**

![Game 3 · Rizzi enters](shots/03-entered-96-3018.png)

### At 31 minutes the best available defender was on the bench

In game 3 Monti was the last recorded marker before goals by two different players. The trainer opened the bench at stop 89, replaced him at 92 and confirmed Gallo at 93. Monti still had 11 energy. The old fatigue rule alone would have kept him. With Italy 0–3 down and shotless, Rizzi came on at the interval with 14 energy for Mancini on 10 and scored at 64. R.C.S won 4–1. These decisions can be examined separately from the result.

### A striker change without another shot

Against Norway, two Italian attempts were already visible at ten minutes. By half-time the drought rule applied despite the early shots. A fresh striker entered at 0–0 with the starter still on 11 energy. Italy created no further attempts. A future policy should check whether the problem is supply before replacing a finisher.

### Memory is a preference, not a ban

In the 2044 Iceland friendly Gudmansson and Sverisson scored. In match 5 the same selected XI would have put Caruso back on Gudmansson. With memory, Costa took that assignment. The solver retained Cattaneo on Sverisson despite the penalty. Sverisson scored the winner at 80. The kickoff preference is evidence of a changed decision. It does not tell us who was responsible at 80.

### A substitute scored, but what else changed?

In match 6 Bulgaria lost a player at 58, and Italy moved the holder forward. With one shot in the log, the trainer replaced Mancini at 67. Sala scored at 72. At nine energy Mancini was above the ordinary fatigue threshold. Italy had also been playing against ten men for fourteen minutes. The goal cannot settle the value of the substitution rule.

### The table and the red card

After five qualifiers Italy had seven points and Norway five from three. The rule treated Italy as protecting a lead. Norway could still reach eleven points. A win gave Italy nine and limited Norway to nine. In game 10 Italy scored first, lost a player at 18 and immediately reassigned his opponent. The 1–0 win makes it easy to forget the risk of that original conservative choice.

The same game also shows why the opening comparison matters. Sorloth had scored against two different assignments. Italy remembered both. The new XI would already have put Caruso on him. Crediting the clean sheet to memory would be a mistake.

### When identical instructions suggest different counters

Ecuador and New Zealand both opened with team mask 75. Italy kept the same High right shape, half pitch and quick release. Against Ecuador the trainer chose short distribution. Against New Zealand the opposing central defenders’ average heading rating fell below 17, triggering a longer pass behind a team pushing forward. The different responses follow from the actual players. A 2–0 win and a 0–0 draw cannot rank the two passing choices.

### How early must the trainer ask?

Italy requested the bench 29 times during play. In 26 cases the next relevant screen gave an opportunity. The longest wait was 14 game minutes. 2 waits lasted ten minutes or more. Half-time changes can bypass this request step.

| Match | Asked | Next screen | Minute | Wait | First later change |
| --- | --- | --- | --- | --- | --- |
| [01 · Poland](01.md) | 66 | substitution opportunity | 72 | 6 | 72 |
| [02 · Greece](02.md) | 58 | substitution opportunity | 58 | 0 | 58 |
| [02 · Greece](02.md) | 71 | substitution opportunity | 72 | 1 | 72 |
| [02 · Greece](02.md) | 76 | substitution opportunity | 77 | 1 | 77 |
| [03 · R.C.S](03.md) | 31 | substitution opportunity | 31 | 0 | 31 |
| [03 · R.C.S](03.md) | 76 | substitution opportunity | 80 | 4 | 80 |
| [04 · Norway](04.md) | 88 | substitution opportunity | 91 | 3 | 91 |
| [05 · Iceland](05.md) | 71 | substitution opportunity | 73 | 2 | 73 |
| [05 · Iceland](05.md) | 88 | post match | 91 | — | — |
| [06 · Bulgaria](06.md) | 52 | substitution opportunity | 58 | 6 | 67 |
| [06 · Bulgaria](06.md) | 86 | substitution opportunity | 89 | 3 | 89 |
| [07 · Sweden](07.md) | 61 | substitution opportunity | 64 | 3 | 64 |
| [07 · Sweden](07.md) | 82 | substitution opportunity | 86 | 4 | 86 |
| [09 · Bulgaria](09.md) | 90 | post match | 92 | — | — |
| [10 · Norway](10.md) | 62 | substitution opportunity | 63 | 1 | 63 |
| [10 · Norway](10.md) | 83 | substitution opportunity | 87 | 4 | 87 |
| [11 · Neth. Antilles](11.md) | 52 | substitution opportunity | 52 | 0 | 52 |
| [12 · Nepal](12.md) | 67 | substitution opportunity | 78 | 11 | 78 |
| [12 · Nepal](12.md) | 85 | substitution opportunity | 87 | 2 | 87 |
| [13 · Ecuador](13.md) | 67 | substitution opportunity | 69 | 2 | 69 |
| [13 · Ecuador](13.md) | 76 | substitution opportunity | 78 | 2 | 78 |
| [13 · Ecuador](13.md) | 82 | substitution opportunity | 82 | 0 | 82 |
| [14 · New Zealand](14.md) | 74 | substitution opportunity | 88 | 14 | 88 |
| [15 · Hungary](15.md) | 71 | substitution opportunity | 71 | 0 | 71 |
| [15 · Hungary](15.md) | 76 | substitution opportunity | 78 | 2 | 78 |
| [15 · Hungary](15.md) | 86 | substitution opportunity | 87 | 1 | 87 |
| [16 · Portugal](16.md) | 76 | substitution opportunity | 78 | 2 | 78 |
| [17 · Uruguay](17.md) | 75 | substitution opportunity | 77 | 2 | 77 |
| [18 · North Korea](18.md) | 86 | post match | 91 | — | — |

### Marking checks by decision screen

| Context | Requested | Immediate | Later only | Unconfirmed |
| --- | --- | --- | --- | --- |
| half time | 4 | 4 | 0 | 0 |
| pause | 53 | 53 | 0 | 0 |
| substitution | 36 | 35 | 1 | 0 |

03   /   Select a fixture

## Match log

Italy first throughout the written log. Screens use the game’s fixture order. Venue labels follow the desk. Select a match to see the choices. Select a screenshot to enlarge it.

| No. | Opponent | Year | Type | Venue | Intent | Lines | Half | Full | Shots | Subs | Stops |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | [01 · Poland](01.md) | 2046 | friendly | away | Left overload | 4-5-1 | 2–0 | 2–0 | 2–4 | 4 | 29 |
| 02 | [02 · Greece](02.md) | 2046 | friendly | home | High right | 4-5-1 | 1–0 | 2–1 | 6–1 | 4 | 41 |
| 03 | [03 · R.C.S](03.md) | 2046 | friendly | home | 4-3-3 | 4-5-1 | 0–3 | 1–4 | 2–11 | 4 | 39 |
| 04 | [04 · Norway](04.md) | 2046 | qualifying | away | High right | 4-5-1 | 0–0 | 0–2 | 2–7 | 2 | 33 |
| 05 | [05 · Iceland](05.md) | 2046 | friendly | away | 4-2-4 | 4-4-2 | 0–0 | 1–2 | 4–5 | 4 | 37 |
| 06 | [06 · Bulgaria](06.md) | 2046 | qualifying | home | 4-5-1 | 4-5-1 | 0–0 | 1–0 | 2–0 | 2 | 33 |
| 07 | [07 · Sweden](07.md) | 2046 | qualifying | away | High right | 4-5-1 | 1–1 | 2–1 | 4–4 | 2 | 36 |
| 08 | [08 · Sweden](08.md) | 2046 | qualifying | home | High right | 4-5-1 | 0–0 | 1–0 | 2–5 | 1 | 29 |
| 09 | [09 · Bulgaria](09.md) | 2046 | qualifying | away | 4-5-1 | 4-5-1 | 0–0 | 0–0 | 0–1 | 1 | 19 |
| 10 | [10 · Norway](10.md) | 2046 | qualifying | home | High right | 4-5-1 | 1–0 | 1–0 | 2–4 | 2 | 32 |
| 11 | [11 · Neth. Antilles](11.md) | 2046 | friendly | home | 4-4-2 | 4-4-2 | 2–0 | 2–0 | 8–2 | 4 | 33 |
| 12 | [12 · Nepal](12.md) | 2046 | friendly | home | 5-4-1 | 5-4-1 | 0–0 | 1–0 | 2–6 | 5 | 42 |
| 13 | [13 · Ecuador](13.md) | 2046 | friendly | home | High right | 4-5-1 | 1–0 | 2–0 | 3–0 | 5 | 38 |
| 14 | [14 · New Zealand](14.md) | 2046 | friendly | home | High right | 4-5-1 | 0–0 | 0–0 | 4–3 | 5 | 36 |
| 15 | [15 · Hungary](15.md) | 2046 | friendly | away | Diamond | 4-4-2 | 1–1 | 2–2 | 5–6 | 5 | 45 |
| 16 | [16 · Portugal](16.md) | 2046 | group stage | away | 4-4-2 | 4-4-2 | 0–1 | 0–2 | 0–8 | 1 | 30 |
| 17 | [17 · Uruguay](17.md) | 2046 | group stage | away | 4-4-2 | 4-4-2 | 0–0 | 0–0 | 0–2 | 1 | 19 |
| 18 | [18 · North Korea](18.md) | 2046 | group stage | away | 4-2-4 | 4-4-2 | 1–1 | 1–1 | 1–1 | 0 | 18 |

04   /   Competition record

## Results in context

| Cycle ending | Competition | Played | W / D / L | For | Against |
| --- | --- | --- | --- | --- | --- |
| 2046 | friendly | 9 | 5 / 2 / 2 | 13 | 9 |
| 2046 | group stage | 3 | 0 / 2 / 1 | 1 | 3 |
| 2046 | qualifying | 6 | 4 / 1 / 1 | 5 | 3 |

Game history · 2045/46 WC — group stage.

**History after fixture 18**

![History after fixture 18](shots/18-history.png)

**Prior desk before final advance**

![Prior desk before final advance](shots/19-desk.png)

**Last desk**

![Last desk](shots/final.png)

**Latest ten history rows**

![Latest ten history rows](shots/19-history.png)

05   /   Method

## How the trainer chose

Goal2 32d041db · goal2-arena d85dda0 · desktop kit 0b2e8acc. The 2046 checkpoint matches the end of report five. The final history screen covers the latest ten rows. I checked the eight completed seasons shared with the previous snapshot, the 2046 totals and the checkpoint chain. The trainer used the game worker, read-only opposition pages, game decisions and native desk actions. It did not control individual movement during open play. The minute adapter retains the clock from pitch ticks. No game rules were changed.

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

Check at 30, the interval, 52, 62 and 76, on game prompts and after goals, cards, substitutions or injuries. Re-read all eight opposition switches. If level or behind, reconsider the attack with no attempts against two or more from 30, or from 60 after a 30-minute gap between observed shot increases. Chase from the interval or earlier when two down. Normally protect from 60 when ahead. A one-goal lead under pressure postpones protection until 80. The reason column records the broad decision state. Use the actual switch and readback columns to see the action.

Refresh a natural outfield post from minute 40 for an energy gain of three when energy is at most eight, or two if booked. Reserve the last change until 82, or 86 in knockout games, unless injured. Revisit roles after changes. Recalculate marking at settled reviews and send one edit at a time. Retry at a fresh pause and consider other pairs while waiting.

For qualifiers after at least three games the policy guards a points lead and presses otherwise. In the finals it presses after two group games on fewer than three points. It does not compute every tie-break, playoff route or second-place scenario. Tactical changes are logged at the first observation. Multiple reviews within a minute are not independent samples.

### Next checks

Separate open play and restarts before penalising a marker. Review the supplier and alternative routes to goal. Track repeated attempts if the screen identifies the shooter. Compare fresh, legal bench options when a side creates nothing. Test the rule against unchanged management in multiple independent careers only after the full loop is reliable.

## Evidence guide

The reassessment log compares the same stopped view twice. Times are game minutes. Stop numbers identify the sequence of actions within a minute.

The eight bits in each mask start at one for positioning, then possession, passing, tackling, defence system, protection, offside and marking. A set bit means push forward, quick pass, long passes, hard tackling, full pitch, stand ground, offside trap or man to man, respectively. Use matchups.csv to read the words. A target value of 0 releases a named mark. An empty value is unconfirmed. Stop 0 in conceded.csv means the opening lineup. Live gaps are momentary observations and include the time taken to make an edit.

The player, event and substitution files use the desktop display names. For original names and player IDs see each fixture’s logs and name map. Decision numbers are local to the worker. Use both fixture and decision number. Player posts run from 0 to 13 in order of GK, SW, CB, LB, RB, DM, CM, LM, RM, AM, LW, RW, CF and ST. Changes in rotation describe the starting eleven. Permissions count new faces relative to the squad at the preview.

[Continuity checks](verification.json) · [Final history](shots/19-history.png) · [Next desk](shots/final.png) · [Season boundary](logs/19.jsonl)
