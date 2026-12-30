# Italy II · The second cycle

<!-- sporting-summary -->

## Sporting summary

**Italy finished third at the 2034 World Cup after missing Euro 2032.**

### 2032 European Championship

**Qualifying** · Third with 6 points (3–0–3). Italy did not qualify. England and Romania finished ahead.

**Friendlies** · 3–5–7 in 15 games.

### 2034 World Cup

**Qualifying** · Second with 9 points (4–1–1). Italy qualified, level on points with group winners Yugoslavia.

**Finals group** · First with six points from three wins. [Romania 4–2](37.md), [Qatar 1–0](38.md), [Paraguay 3–0](39.md).

**Knockouts** · Round of 16 against [Egypt 1–0](40.md). Quarter-final against [Germany 2–1](41.md). Semi-final against [England 0–1](42.md). Third-place match against [Eire 0–0 (4–3 on penalties)](43.md).

The third-place match ended goalless after extra time. Italy won the shootout 4–3.

**Friendlies** · 3–5–1 in 9 games.

Records show wins–draws–losses. Scores list Italy first. A win earns two points.

<!-- end-sporting-summary -->

[Report one](../italy) · [Issue #1](https://github.com/diegoami/goal2-arena/issues/1) · [Download the interactive journal](https://github.com/diegoami/goal2-arena/raw/refs/heads/walkthrough/italy-2032-2034/docs/italy-ii/Italy.html) · [Match index](#match-log) · [Screenshots](shots)

**43 matches · 992 decision stops · 156 substitutions · 6 Italian injuries**

Italy finished third at the World Cup. See [the red card against Egypt](40.md), [the semifinal](42.md) and [the shootout](43.md). Compare [the two injuries at Malta](02.md), [ten men against England](03.md), [two reversals against Germany](16.md) or [a spare defender against Yugoslavia](23.md). Read the reports here or download Italy.html for the offline version.

[Fixtures](results.csv) · [Decisions](decisions.csv) · [Players](players.csv) · [Rotation](rotation.csv) · [Permissions](permissions.csv) · [Substitutions](substitutions.csv) · [Events](events.csv) · [Raw logs](logs) · [Alternative decisions](alternatives.jsonl) · [Desk checks](tour.jsonl) · [Pool actions](pick.jsonl) · [Finals refusal](same.jsonl)

01   /   Decision coverage

## From the same desk

The trainer began with the actual Italy squad, schedule and history from report one. It selected each side and managed every match through the game worker. I reviewed those choices and tried alternatives on separate copies. Fixture 01 here is match 40 of the career. Italy missed the European finals and finished third in the World Cup, beating Eire 4–3 on penalties after 0–0.

**My priority for the next version is to compare complete lineups after each proposed change.** At Malta, using a right-back up front spent the only natural cover on that flank. Against England, the trainer refreshed a midfielder even though a forward could legally replace the sweeper.

| Decision | Coverage | Evidence | Remaining question |
| --- | --- | --- | --- |
| Pool permissions | Exercised | 11 checks allowed selection during finals calendar stages. 10 checks refused a pool pick. [13 · N.Ireland](13.md) shows the first stage 3 decision. | The prototype checks one eligible candidate before selecting the squad. It does not automate separate transactions on the desk. |
| Rotation | Exercised | Median 5 changes between starting lineups. [08 · Romania](08.md) replaced nine starters. | The three-point incumbent bonus has little effect against large condition differences. The trainer has no explicit continuity target. |
| Cover injuries | Exercised | 6 of 6 injuries followed by a substitution of that player. 1 injury changes crossed club positions. [02 · Malta](02.md) | An emergency replacement can consume cover for another role. |
| Manage bookings | Partial | 6 changes removed a player booked in that match. [01 · France](01.md) | Card risk can trigger a change too early. Previous bookings are no longer treated as fresh incidents. |
| Ten men | Exercised | [40 · Egypt](40.md) · Ricci covered right-back immediately. Compare [03 · England](03.md) when the dismissed player was a forward. | An automatic defensive repair covers a lost defender only. An attacking reshuffle still needs a decision. |
| Protect a lead | Exercised | [05 · Finland](05.md), [06 · Belgium](06.md), [07 · Turkey](07.md) + 14 more | The automatic response slows passing. It does not calculate the value of a draw. |
| Chase and reset | Exercised | [16 · Germany](16.md) · back to normal at 84, forward again at 87, no changes left. | Restarting the old plan at every equaliser ignores time and territory. |
| Marking | Partial | 33 matches · [01 · France](01.md), [03 · England](03.md), [04 · Albania](04.md) + 30 more | Initial assignment only. Recheck after the marker or target comes off. |
| Goals and stoppages | Exercised | 99 accepted event pauses. [08 · Romania](08.md) includes a disallowed goal. | A stoppage may already be open. The score at the decision governs the response. |
| Table pressure | Missed | [12 · Romania](12.md) · England were already out of reach, Romania could still pass Italy. | The report checks standings. The policy does not use points or remaining matches. |
| Extra time and penalties | Exercised | [41 · Germany](41.md) · protected a lead at 118. [43 · Eire](43.md) · submitted eleven takers and verified the first five. | The rule ranks visible penalty skill alone. The outcome cannot validate that ranking. |
| Captain and set pieces | Untested | Game defaults retained. | No claim that automatic selection found the best leader or taker. |

02   /   Close calls

## Would I make the same choice?

### Egypt · cover the flank immediately

In the first report, Moretti was dismissed against Greece and no automatic review followed. In the round of 16 he was dismissed again. This time the trainer paused at 26, moved Ricci back from right midfield and confirmed the new post. Italy gave up some width but did not have to sacrifice a striker or use a substitution. Both changes were still available. See [40 · Egypt](40.md).

**26′ · Moretti dismissed**

![26′ · Moretti dismissed](shots/40-bench-830-2580.png)

**Ricci · right midfield**

![Ricci · right midfield](shots/40-bench-830-2968.png)

**Ricci · right-back after the edit**

![Ricci · right-back after the edit](shots/40-bench-831-2968.png)

### England · a change I would decline

At 0–0 in the semifinal, the automatic energy threshold fired in the first minute. The trainer used half its allowance at 3 for a three-cell gain at right-back. Barbieri was neither booked nor injured. A three-cell advantage should carry less weight when 87 minutes and possible extra time remain. See [42 · England](42.md).

### France · defend the hold

At 18, one goal down, the trainer kept the structure and requested the bench. The decision turned on an early booking, 12 energy, a fresh reserve and a live assignment on Papin. I would keep the shape and wait on the substitution unless the marker was struggling again. The swap at 19 gained only two energy cells. A request at 18 did not guarantee an immediate change.

### Malta · retain right-back cover

At 13, with the score level, the second striker injury left no fresh natural striker. The automatic rule liked Stroppa’s energy and dribbling. Sala was a centre-forward and a better shooter. I would accept three fewer energy cells to keep a natural right-back in reserve. The alternative branch confirmed the game would take Sala at centre-forward. Both branches spent one change.

| Candidate | Club post | Energy / 14 | Shooting | Control | Dribbling | Decision |
| --- | --- | --- | --- | --- | --- | --- |
| G Stroppa | RB | 14 | 16 | 14 | 18 | Main run · ST |
| L Sala | CF | 11 | 17 | 15 | 10 | Branch · CF |

**Main path · Stroppa after the change**

![Main path · Stroppa after the change](shots/02-bench-43-315.png)

**Alternate path · Sala after the change**

![Alternate path · Sala after the change](shots/02-bench-10041-2611.png)

### England · distinguish the early hold from the late chase

With a centre-forward dismissed at 8, holding five defenders at 0–0 was reasonable. At 81, a goal down and with one substitution, I would trade the sweeper for another attacker. On a copy the game accepted De Angelis for Albertini. That left four defenders, three midfielders and two active forwards. The screen counts the dismissed player in its formation label. Check the red card against the eleven before counting available players.

**After the dismissal · Valentini sent off**

![After the dismissal · Valentini sent off](shots/03-bench-63-2609.png)

**Alternate path · the displayed 4-3-3 includes the dismissed player**

![Alternate path · the displayed 4-3-3 includes the dismissed player](shots/03-shape-10080.png)

### Germany · make changes after the last substitution

Five swaps at 76 left no injury cover. The two score changes that followed still allowed instructions. I would keep one reserve available and use the same event checks. The sequence shows what the controls permitted. It cannot explain the late goal.

**84′ · level again**

![84′ · level again](shots/16-shape-305.png)

**87′ · attack again**

![87′ · attack again](shots/16-shape-308.png)

### Yugoslavia · use the extra man without a substitution

In the first World Cup qualifier, Stojkovic went off at 56 with the match level. The trainer requested a replacement for a tiring striker. On a separate copy, moving Albertini into central midfield at 57 changed 5-3-2 to 4-4-2. I favour that move to gain a passing option while retaining two substitutions. Losing the spare defender increases the risk on a counter.

**57′ · main path before the request**

![57′ · main path before the request](shots/23-shape-472.png)

**57′ · alternative without a substitution**

![57′ · alternative without a substitution](shots/23-shape-10472.png)

### Cyprus · a decision I would revisit after a win

Italy pushed forward at 0–2 after ten minutes. When the score became 1–2 at 38, the trainer switched the instruction off because its early trigger requires a two-goal deficit. The eventual 4–2 win leaves the question open. A manager could check chance quality and possession before undoing an attacking change with the team still behind.

### Yugoslavia away · the request is not the swap

At 76 the trainer was level with one change left. Two options each offered six energy cells. The code used the larger player ID to break that tie and asked for the bench. By the time the game allowed a swap at 79, Gatti had lost a further cell. Refreshing the options left Russo on. His goal at 84 was unknowable. I would keep the fresh check but replace the ID tie-break with a comparison of the roles and match situation.

| Minute | Russo · CF | Gatti · LM | Decision |
| --- | --- | --- | --- |
| 76 | 8 → 14 | 8 → 14 | Request the bench |
| 79 | 8 → 14 | 7 → 14 | Gentile replaces Gatti |
| 85 | Still playing | Off | Slow the tempo after Russo scores |

### What changed since report one?

Previously the calendar shut out the entire pool during finals stages. The revised trainer uses the native pool response and selects within the squad when refused. It tracks new bookings from match events, carries a centre-forward and striker slot on the bench, accepts emergency cover and reviews goals, injuries and dismissals between the regular pauses.

### One player, three answers

On separate desk copies I selected pool goalkeeper L Sanna (2696) with the same Enter action. After Egypt the game refused a change on tour. After South Africa it let me mark him. After the World Cup opener it refused because the finals squad was locked. All three desks showed stage 7. Marking a player alone did not recruit him.

**After Egypt · on tour**

![After Egypt · on tour](shots/pick-32.png)

**After South Africa · selection allowed**

![After South Africa · selection allowed](shots/pick-35.png)

**After Romania · finals lock**

![After Romania · finals lock](shots/picked2696-37.png)

At the desk after Scotland, the game allowed a mark on 3057. By the pre-match decision against Romania the pool check on that player returned finals. A trainer that waits for pre-match can miss its last recruitment window. Review the squad at the desk before advancing.

**Before advancing · pick allowed**

![Before advancing · pick allowed](shots/pick-36.png)

**After the opener · same candidate refused**

![After the opener · same candidate refused](shots/pick-37.png)

| Fixture | Stage | Permission | Pool to XI | Pool to bench |
| --- | --- | --- | --- | --- |
| [13 · N.Ireland](13.md) | 3 | allowed | 4 | 5 |
| [14 · Albania](14.md) | 3 | allowed | 2 | 4 |
| [15 · Portugal](15.md) | 3 | allowed | 3 | 2 |
| [16 · Germany](16.md) | 3 | allowed | 3 | 5 |
| [17 · Russia](17.md) | 3 | allowed | 6 | 5 |
| [18 · Switzerland](18.md) | 3 | allowed | 2 | 5 |
| [19 · Turkey](19.md) | 3 | allowed | 3 | 6 |
| [20 · Norway](20.md) | 3 | allowed | 6 | 6 |
| [21 · Bulgaria](21.md) | 3 | allowed | 4 | 9 |
| [32 · Egypt](32.md) | 7 | allowed | 5 | 6 |
| [33 · Mozambique](33.md) | 7 | tour | 0 | 0 |
| [34 · Zaire](34.md) | 7 | tour | 0 | 0 |
| [35 · South Africa](35.md) | 7 | tour | 0 | 0 |
| [36 · Scotland](36.md) | 7 | allowed | 1 | 1 |
| [37 · Romania](37.md) | 7 | finals | 0 | 0 |
| [38 · Qatar](38.md) | 7 | finals | 0 | 0 |
| [39 · Paraguay](39.md) | 7 | finals | 0 | 0 |
| [40 · Egypt](40.md) | 8 | finals | 0 | 0 |
| [41 · Germany](41.md) | 8 | finals | 0 | 0 |
| [42 · England](42.md) | 8 | finals | 0 | 0 |
| [43 · Eire](43.md) | 8 | finals | 0 | 0 |

03   /   Select a fixture

## Match log

Italy first throughout the written log. Game screens list the home team first. Select a match to see the choices. Select a screenshot to enlarge it.

| No. | Opponent | Year | Type | Venue | Shape | Half | Full | Shots | Subs | Stops |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | [01 · France](01.md) | 2032 | friendly | away | 5-3-2 | 0–1 | 1–1 | 2–6 | 5 | 30 |
| 02 | [02 · Malta](02.md) | 2032 | friendly | home | 4-4-2 | 0–1 | 0–1 | 3–3 | 5 | 27 |
| 03 | [03 · England](03.md) | 2032 | qualifying | away | 5-3-2 | 0–0 | 0–1 | 0–10 | 2 | 26 |
| 04 | [04 · Albania](04.md) | 2032 | friendly | home | 5-3-2 | 2–0 | 4–0 | 4–5 | 5 | 33 |
| 05 | [05 · Finland](05.md) | 2032 | qualifying | home | 5-3-2 | 1–0 | 2–0 | 2–8 | 2 | 18 |
| 06 | [06 · Belgium](06.md) | 2032 | friendly | away | 4-4-2 | 1–0 | 1–1 | 4–5 | 5 | 28 |
| 07 | [07 · Turkey](07.md) | 2032 | friendly | away | 5-3-2 | 1–0 | 1–0 | 3–0 | 5 | 23 |
| 08 | [08 · Romania](08.md) | 2032 | qualifying | away | 5-3-2 | 0–0 | 1–0 | 3–1 | 2 | 17 |
| 09 | [09 · Wales](09.md) | 2032 | friendly | home | 5-3-2 | 0–0 | 0–0 | 4–1 | 5 | 23 |
| 10 | [10 · England](10.md) | 2032 | qualifying | home | 5-3-2 | 0–2 | 1–2 | 3–3 | 2 | 20 |
| 11 | [11 · Finland](11.md) | 2032 | qualifying | away | 5-3-2 | 1–0 | 2–0 | 3–1 | 2 | 17 |
| 12 | [12 · Romania](12.md) | 2032 | qualifying | home | 5-3-2 | 0–1 | 0–1 | 4–4 | 2 | 19 |
| 13 | [13 · N.Ireland](13.md) | 2032 | friendly | home | 5-3-2 | 0–2 | 0–2 | 0–5 | 5 | 25 |
| 14 | [14 · Albania](14.md) | 2032 | friendly | away | 5-3-2 | 0–1 | 1–2 | 1–5 | 5 | 30 |
| 15 | [15 · Portugal](15.md) | 2032 | friendly | away | 5-3-2 | 1–1 | 1–1 | 2–7 | 5 | 26 |
| 16 | [16 · Germany](16.md) | 2032 | friendly | home | 5-3-2 | 0–1 | 1–2 | 4–7 | 5 | 30 |
| 17 | [17 · Russia](17.md) | 2032 | friendly | home | 5-3-2 | 0–0 | 0–1 | 0–13 | 5 | 30 |
| 18 | [18 · Switzerland](18.md) | 2032 | friendly | away | 5-3-2 | 1–1 | 1–2 | 2–2 | 5 | 22 |
| 19 | [19 · Turkey](19.md) | 2032 | friendly | away | 5-3-2 | 0–0 | 0–0 | 2–3 | 5 | 19 |
| 20 | [20 · Norway](20.md) | 2032 | friendly | home | 4-4-2 | 1–1 | 1–2 | 3–3 | 5 | 27 |
| 21 | [21 · Bulgaria](21.md) | 2032 | friendly | home | 5-3-2 | 0–0 | 1–0 | 3–0 | 5 | 22 |
| 22 | [22 · N.Ireland](22.md) | 2034 | friendly | away | 5-3-2 | 1–2 | 1–3 | 2–9 | 5 | 33 |
| 23 | [23 · Yugoslavia](23.md) | 2034 | qualifying | home | 5-3-2 | 0–0 | 0–0 | 2–2 | 2 | 21 |
| 24 | [24 · Wales](24.md) | 2034 | friendly | home | 5-3-2 | 0–0 | 0–0 | 2–2 | 5 | 17 |
| 25 | [25 · Switzerland](25.md) | 2034 | friendly | away | 5-3-2 | 0–0 | 1–0 | 5–2 | 5 | 20 |
| 26 | [26 · Norway](26.md) | 2034 | friendly | home | 4-4-2 | 1–0 | 1–1 | 1–2 | 5 | 24 |
| 27 | [27 · Cyprus](27.md) | 2034 | qualifying | away | 5-3-2 | 1–0 | 1–0 | 5–3 | 2 | 20 |
| 28 | [28 · Belgium](28.md) | 2034 | qualifying | home | 4-4-2 | 0–0 | 1–0 | 3–2 | 2 | 17 |
| 29 | [29 · Belgium](29.md) | 2034 | qualifying | away | 4-4-2 | 0–2 | 1–3 | 5–5 | 2 | 25 |
| 30 | [30 · Cyprus](30.md) | 2034 | qualifying | home | 5-3-2 | 1–2 | 4–2 | 8–7 | 2 | 27 |
| 31 | [31 · Yugoslavia](31.md) | 2034 | qualifying | away | 5-3-2 | 1–0 | 2–1 | 3–8 | 2 | 24 |
| 32 | [32 · Egypt](32.md) | 2034 | friendly | away | 5-3-2 | 1–0 | 1–0 | 3–4 | 5 | 20 |
| 33 | [33 · Mozambique](33.md) | 2034 | friendly | away | 5-3-2 | 0–0 | 2–1 | 5–3 | 5 | 27 |
| 34 | [34 · Zaire](34.md) | 2034 | friendly | away | 5-3-2 | 0–0 | 0–0 | 0–8 | 5 | 23 |
| 35 | [35 · South Africa](35.md) | 2034 | friendly | away | 5-3-2 | 1–1 | 1–1 | 3–5 | 4 | 20 |
| 36 | [36 · Scotland](36.md) | 2034 | friendly | home | 5-3-2 | 0–0 | 0–0 | 4–2 | 5 | 18 |
| 37 | [37 · Romania](37.md) | 2034 | group stage | home | 5-3-2 | 1–1 | 4–2 | 5–9 | 2 | 24 |
| 38 | [38 · Qatar](38.md) | 2034 | group stage | away | 5-3-2 | 1–0 | 1–0 | 3–1 | 2 | 14 |
| 39 | [39 · Paraguay](39.md) | 2034 | group stage | away | 4-4-2 | 2–0 | 3–0 | 4–2 | 2 | 21 |
| 40 | [40 · Egypt](40.md) | 2034 | last 16 | home | 5-3-2 | 1–0 | 1–0 | 1–4 | 1 | 18 |
| 41 | [41 · Germany](41.md) | 2034 | qtr-final | away | 5-3-2 | 1–1 | 2–1 AET | 2–8 | 2 | 25 |
| 42 | [42 · England](42.md) | 2034 | semi-final | home | 5-3-2 | 0–1 | 0–1 | 2–6 | 2 | 22 |
| 43 | [43 · Eire](43.md) | 2034 | 3rd place | away | 5-3-2 | 0–0 | 0–0 (4–3 pens) | 1–1 | 2 | 20 |

04   /   Competition record

## Results in context

| Cycle ending | Competition | Played | W / D / L | For | Against |
| --- | --- | --- | --- | --- | --- |
| 2032 | friendly | 15 | 3 / 5 / 7 | 13 | 15 |
| 2032 | qualifying | 6 | 3 / 0 / 3 | 6 | 4 |
| 2034 | 3rd place | 1 | 1 / 0 / 0 | 0 | 0 |
| 2034 | friendly | 9 | 3 / 5 / 1 | 7 | 6 |
| 2034 | group stage | 3 | 3 / 0 / 0 | 8 | 2 |
| 2034 | last 16 | 1 | 1 / 0 / 0 | 1 | 0 |
| 2034 | qtr-final | 1 | 1 / 0 / 0 | 2 | 1 |
| 2034 | qualifying | 6 | 4 / 1 / 1 | 9 | 6 |
| 2034 | semi-final | 1 | 0 / 0 / 1 | 0 | 1 |

Italy won Group F, beat Egypt in the last 16, beat Germany in extra time and lost to England in the semifinal. The third-place match against Eire ended 0–0 after extra time. The game counts the 4–3 shootout as a win, with no shootout kicks added to goals. See [43 · Eire](43.md) for the order and all ten kicks.

European qualifying ended with England on ten points, Romania on seven, Italy on six and Finland on one. Before the last qualifier, Italy were second on six points and Romania had three with two games to play. A draw would have kept Italy ahead even if Romania won its other game. The tournament record matters when judging the risks worth taking.

**Before Italy’s final qualifier**

![Before Italy’s final qualifier](shots/11-table.png)

**Completed European group**

![Completed European group](shots/ec-group.png)

In World Cup qualifying the two leaders finished level on nine. Yugoslavia had a goal difference of +11, Italy +3. The next career history entry confirmed Italy reached the finals. Across the two meetings, Italy took three points under the game’s two-points-for-a-win system.

**Completed World Cup qualifying group**

![Completed World Cup qualifying group](shots/wc-group.png)

Game history · 2031/32 EC — qualifying · 2033/34 WC — third. The manager stayed in office. The next cycle is untouched.

**Last desk**

![Last desk](shots/final.png)

**Full career history**

![Full career history](shots/44-history.png)

05   /   Audit notes

## How to read the evidence

Goal2 32d041db · goal2-arena d85dda0 · desktop kit 0b2e8acc. One continued save, with no result rerolls. After the third game I restarted the worker from that checkpoint to retain just the clock from pitch ticks. The match engine and its decisions were unchanged. The log checks each starting state against the preceding finish, including the first report’s closing fingerprint.

Every game used the prototype. The manager selected players at pre-match from the real game preview. The exact answers and rule reasons were recorded at the decision stop. Match commentary and recommendations in this report are my later review. The manager used no future results or random numbers to choose actions. The game’s own match rules supplied five friendly changes and two in qualifiers for this run.

Each image is an offscreen render of the game’s Qt interface. Prior desk and squad screens come from the preceding save. Full-time boards use recorded statistics, goals and minutes with a shortened header. For selected cases, I replayed logged decisions on a copy, checked context, time, score, XI, tactics and remaining changes, then rendered the game’s bench and tactics screens from the stopped worker. Alternative paths end after an accepted change. No alternative score is inferred.

The UI and worker sometimes give different names to generated players. Use the ID in the lineup and the names file for that fixture. Raw scores list the away team first. Written scores are Italy first, while game boards show the home team first. Each decision number is local to a worker session. Following a dismissal, the UI may retain the sent-off player in the formation count.

#### How the policy chooses

For each post, three relevant skills count in the ratio 5 to 3 to 2. Skill quality is 70% of the score, energy 20% and fitness 10%. Penalties apply for the wrong natural post, wrong foot on the flank and low energy. Selection proceeds one position at a time with a small incumbent preference. Two central forwards invite a sweeper if the 5-3-2 score falls within three points of the 4-4-2. The bench reserves nine roles, including two central attacking roles. This greedy method can leave weak cover elsewhere.

Normal changes target a natural replacement for a player on eight energy or less with at least a three-cell gain. A fresh booking lowers the required gain to one. The final change is held until 75 unless an injury intervenes. A medical change permits a player from a different role and favours a direct replacement. The manager reviews the break, 62 and 76 minutes, event pauses and offered substitutions. Two goals down or behind from 60, it pushes up. From 70 it can press across the full pitch.

### Next acceptance checks

1. Compare the whole lineup before accepting an emergency swap. Reassign marking and verify who remains available if another player goes off.
2. Count active players after a red. Reconsider the shape when the score changes and preserve cover for a second injury.
3. Use visible standings and outstanding fixtures. Record when a draw helps, when a win is essential and when qualification is already out of reach.
4. Test desk recruitment and the transition to pre-match separately. Keep repeated career comparisons for after the complete management loop works.

## Evidence guide

The player, event and substitution files use the desktop display names. For original names and player IDs see each fixture’s logs and name map. Decision numbers are local to the worker. Use both fixture and decision number. Player posts run from 0 to 13 in order of GK, SW, CB, LB, RB, DM, CM, LM, RM, AM, LW, RW, CF and ST. Changes in rotation describe the starting eleven. Permissions count new faces relative to the squad at the preview.

[Continuity checks](verification.json) · [Final history](shots/44-history.png) · [Next desk](shots/final.png) · [End of cycle](logs/44.jsonl)
