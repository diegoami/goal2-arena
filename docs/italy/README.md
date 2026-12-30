# Italy · The trainer’s notebook

<!-- sporting-summary -->

## Sporting summary

**Italy missed Euro 2028 and went out in the 2030 World Cup group stage.**

### 2028 European Championship

**Qualifying** · Second with 8 points (3–2–1). Italy did not qualify. France also earned eight points and finished first.

**Friendlies** · 3–3–9 in 15 games.

### 2030 World Cup

**Qualifying** · Second with 7 points (3–1–2). Italy qualified behind France.

**Finals group** · Eliminated with three points. [Brazil 1–0](37.md), [Israel 1–1](38.md), [Germany 1–2](39.md).

Italy were second after their last match, with Brazil and Israel still to play each other. Career history confirms elimination. The captured table does not show the final order.

**Friendlies** · 1–4–4 in 9 games.

Records show wins–draws–losses. Scores list Italy first. A win earns two points.

<!-- end-sporting-summary -->

[Issue #1](https://github.com/diegoami/goal2-arena/issues/1) · [Download the interactive journal](https://github.com/diegoami/goal2-arena/raw/refs/heads/walkthrough/italy-2028-2030/docs/italy/Italy.html) · [Results](results.csv) · [Decision log](decisions.csv) · [Screenshots](shots) · [Raw logs](logs)

**39 matches · 697 decision stops · 109 substitutions · 14 Italy injuries**

[Jump to the fixture list](#match-log) or start with [Russia](01.md). For three missed opportunities, see [Denmark](20.md), [Greece](24.md) and [Israel](38.md). Download Italy.html and open it locally for expandable tables and enlarged images.

Italy missed the European finals and reached the World Cup group stage. The season ended at the next qualifying desk. Assess the choices using what the manager knew at the time. A single career cannot measure the effect of a tactic.

01   /   Decision coverage

## Which choices did we actually test?

One continuous career. I managed the first four matches manually through the game worker and prepared the fifth desk. A rule-based trainer then managed the fixtures, including live stops. Separate tests used copies of the saved career and never changed its results.

**Two things to fix first.** Check whether recruitment is actually closed before discarding the pool. Reassess immediately after a sending-off, even when substitutions are exhausted.

| Decision | Evidence | What happened | Limit or next check |
| --- | --- | --- | --- |
| Scout the next opponent | Exercised | All match previews include opposing posts and player cards. [01 · Russia](01.md) shows two central threats. | The automated choice uses counts and finisher quality. No opponent history or scouting model. |
| Assess the pool | Exercised | 39 snapshots of 20 selected players and 80 pool entries. [02 · France](02.md), [19 · Eire](19.md), [20 · Denmark](20.md) + 3 more | Availability is checked separately from condition. The stage rule sometimes excluded eligible pool players. |
| Make desk call-ups | Partial | [05 · N.Ireland](05.md) · five committed edits before Northern Ireland. Two pool call-ups, two promotions from the bench and a return to club post. | Most later selection happened at pre-match. No autonomous desk transaction loop. |
| Change the XI and bench | Exercised | 22 matches · [01 · Russia](01.md), [02 · France](02.md), [03 · Hungary](03.md) + 19 more with pool moves. [12 · Albania](12.md) shows why cover matters. | Reserve slots target fixed posts. No explicit sweeper or centre-forward slot. |
| Natural roles and feet | Partial | Club post, foot, condition and role weights are in the selection data. See [08 · N.Ireland](08.md) for a makeshift sweeper. | Greedy selection can use a good specialist in another role. No global reshuffle search. |
| Formation | Exercised | [01 · Russia](01.md) · 5-3-2. [03 · Hungary](03.md) · 4-4-2. [04 · Switzerland](04.md) · two wingers and a lone striker at 63. | Only the manual segment reorganised in play. Automatic starters came from two shapes. |
| Team tactics | Exercised | 26 matches · [03 · Hungary](03.md), [04 · Switzerland](04.md), [05 · N.Ireland](05.md) + 23 more with at least one live switch. | Later choices adjust only push forward, tempo and defensive reach during play. |
| Assign and clear marks | Exercised | 24 matches · [01 · Russia](01.md), [02 · France](02.md), [03 · Hungary](03.md) + 21 more. [03 · Hungary](03.md) cleared a mark. | Later code does not rematch a marker when an opponent departs. |
| Personal instructions | Separate test | Vialli’s push-forward override was set and cleared. The next pre-match view confirmed both. | No automatic override review. See controls.jsonl. |
| Captain | Separate test | Costacurta and Albertini displayed 14 leadership cells. The worker accepted Costacurta. | Career retained game captain. No succession plan. |
| Assistant and extra places | Separate test | Assistant proposed a changed 20. A separate 22-place save retained Horsepool and Nicholls, and the worker offered 11 bench players. | Main run used arena’s 20 and its five friendly / two qualifier changes. |
| Set pieces | Partial | 30 matches · [01 · Russia](01.md), [02 · France](02.md), [03 · Hungary](03.md) + 27 more using the default. Vialli selected at 32 in a branch. | Branch tested a legal alternative. No dead-ball policy by type. |
| Hold or intervene | Exercised | [02 · France](02.md) · held with energy 10–11 and two changes. [01 · Russia](01.md) · striker change at 1–1 with energy 8. | A hold includes its visible constraints. It need not predict a win. |
| Request, cancel, wait | Exercised | [04 · Switzerland](04.md) · request at 62, acceptance and swaps at 63. A separate run confirmed cancellation and rejection of an immediate swap. | A timeout left the request active. The separate run saw 26 offers expire. Cancel explicitly. |
| Cover injury | Exercised | 12 matches · [12 · Albania](12.md), [14 · Germany](14.md), [15 · Cyprus](15.md) + 9 more. [12 · Albania](12.md) · left midfield covered at 50. | Like-for-like can select a depleted reserve or find none. Check emergency cover. |
| Manage a lead | Partial | [05 · N.Ireland](05.md), [08 · N.Ireland](08.md), [15 · Cyprus](15.md) + 3 more. In match 08 the final goal came after the last planned review. | Schedule a fresh decision after goals, even when no prompt appears. |
| Chase a goal | Exercised | [11 · France](11.md), [14 · Germany](14.md), [16 · Finland](16.md) + 15 more. Compare the manual double change in match 04. | The automatic rule does not reassess attacking personnel or table requirements. |
| Yellow cards | Partial | [10 · Albania](10.md) · newly booked forward stayed on. [24 · Greece](24.md) · Albertini carried a prior yellow. | The rule conflates a carried card and a new booking. Use the actual match event as well as the card. |
| Ten men | Missed | [24 · Greece](24.md) · red at 90. A replay paused and moved Donadoni to right-back despite a zero budget. | The live policy missed the event. The branch verified a legal repair. See red.jsonl. |
| Suspension | Exercised | [25 · Wales](25.md) · suspended Moretti was excluded after the Greece red. | Use current eligibility, not a guessed duration. |
| Table and stakes | Missed | [12 · Albania](12.md) · Italy had played six qualifiers and France five. The group was still unsettled. | A draw was handled like any other draw. The controller never computed qualification scenarios. |
| Squad restrictions | Partial | The calendar heuristic restricted selection in 17 fixtures. Two desk exchanges exposed an early restriction. After Brazil, the native check refused recruitment. | Use the native permission check. A calendar stage alone is insufficient. |
| Save and advance | Exercised | 39 completed rounds with state fingerprints. Opening four replayed to the same checkpoint. | Snapshots rewrap worker state. They do not reconstruct the desktop publication ledger. |
| Unreached situations | Untested | No demonstrated emergency keeper replacement, penalty shootout order or extra-time intervention in the manual segment. | Coverage requires a real opportunity and action. Never award credit for code alone. |

02   /   Checks on isolated copies

## When the calendar misled the trainer

Italy missed the continental finals. During the same calendar period the national team still played friendlies. The trainer treated stage 3 as a blanket lock. The game accepted a pool exchange before Germany, preserved it through reload and left fixture 840 unchanged.

**Berti at sweeper · natural DM**

![Berti at sweeper · natural DM](shots/gate-before.png)

**Baresi available in the pool**

![Baresi available in the pool](shots/gate-candidate.png)

**Baresi in the squad after reload**

![Baresi in the squad after reload](shots/gate-after.png)

### Why checking reserve quality mattered

Against Denmark, Vialli went off injured at 58. Sanna was the natural reserve striker but had only 3 of 14 energy cells. Before the match, a desk copy accepted Schillaci with 14 cells in his place. No alternate result is needed to establish that the trainer missed this option.

**Sanna · original reserve**

![Sanna · original reserve](shots/depth-before.png)

**Schillaci · available alternative**

![Schillaci · available alternative](shots/depth-candidate.png)

**Schillaci selected in the test**

![Schillaci selected in the test](shots/depth-after.png)

### Red card with no substitutions left

Against Greece, Moretti was dismissed at 90. The main trainer had already made all five changes. The next decision it saw was full time. In a separate replay I checked the preceding 21 prompts, paused on the sending-off and moved Donadoni from right midfield to right-back. The worker confirmed post 8 → 4, with zero changes left. The next desk showed Moretti suspended.

**Moretti suspended after Greece**

![Moretti suspended after Greece](shots/suspension.png)

### Same stage, different permissions

Both desks showed stage 7. After match 36 the native pool check and assistant allowed recruitment. After the World Cup opener against Brazil they both refused with the reason “finals”. The second desk still allowed changes within the selected squad. Check permission again at the moment of each edit.

### One change left, no matching forward

At 66 against Israel, Italy trailed 0–1. Schillaci equalised at 67 on the main path, before the next bench review. Centre-forward 2609 had zero energy and an injury flag. The trainer inspected the bench repeatedly, then used the last change at right-back at 77. On a copy I replaced 2609 with Donadoni (10 energy) at 66 and moved him to right wing. The refresh showed one striker, a winger and no injured starter. This costs central presence and the last change. It establishes a legal choice, with no claim about the result. See israel.jsonl.

#### Optional replay observations · no causal claim

Each row is a single alternative path. A changed input can change later events and the use of randomness. These contrasts do not estimate the value of the decisions. The last row changes a group of actions.

| Fixture | Different input | Career | Alternative |
| --- | --- | --- | --- |
| [01 · Russia](01.md) | Keep Schillaci on at halftime | 3–1 | 2–2 |
| [02 · France](02.md) | Retain quick passes, same mark | 1–0 | 2–4 |
| [03 · Hungary](03.md) | Keep half-pitch pressure at halftime | 1–2 | 0–1 |
| [04 · Switzerland](04.md) | Skip the 62nd-minute request and subsequent changes | 0–2 | 2–3 |

03   /   Select a fixture

## Match log

Italy first throughout the written log. Game screens list the home team first. Select a match to see the choices. Select a screenshot to enlarge it.

| No. | Opponent | Year | Type | Venue | Shape | Half | Full | Shots | Subs | Stops |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | [01 · Russia](01.md) | 2028 | friendly | home | 5-3-2 | 1–1 | 3–1 | 3–3 | 1 | 7 |
| 02 | [02 · France](02.md) | 2028 | qualifying | home | 5-3-2 | 0–0 | 1–0 | 4–5 | 0 | 7 |
| 03 | [03 · Hungary](03.md) | 2028 | friendly | away | 4-4-2 | 0–0 | 1–2 | 3–4 | 0 | 10 |
| 04 | [04 · Switzerland](04.md) | 2028 | friendly | away | 4-4-2 | 0–2 | 0–2 | 0–4 | 3 | 16 |
| 05 | [05 · N.Ireland](05.md) | 2028 | qualifying | home | 4-4-2 | 1–0 | 4–0 | 5–2 | 2 | 17 |
| 06 | [06 · Greece](06.md) | 2028 | friendly | home | 4-4-2 | 0–0 | 0–0 | 3–3 | 5 | 19 |
| 07 | [07 · Spain](07.md) | 2028 | friendly | home | 5-3-2 | 2–1 | 3–1 | 7–2 | 5 | 19 |
| 08 | [08 · N.Ireland](08.md) | 2028 | qualifying | away | 5-3-2 | 2–1 | 3–3 | 4–7 | 2 | 19 |
| 09 | [09 · Bulgaria](09.md) | 2028 | friendly | away | 5-3-2 | 1–0 | 1–1 | 3–3 | 5 | 17 |
| 10 | [10 · Albania](10.md) | 2028 | qualifying | home | 5-3-2 | 0–0 | 2–0 | 2–4 | 2 | 16 |
| 11 | [11 · France](11.md) | 2028 | qualifying | away | 5-3-2 | 0–2 | 0–2 | 3–5 | 2 | 19 |
| 12 | [12 · Albania](12.md) | 2028 | qualifying | away | 5-3-2 | 0–0 | 1–1 | 2–7 | 2 | 17 |
| 13 | [13 · Romania](13.md) | 2028 | friendly | away | 5-3-2 | 0–0 | 0–0 | 2–10 | 3 | 21 |
| 14 | [14 · Germany](14.md) | 2028 | friendly | home | 5-3-2 | 0–1 | 0–3 | 1–8 | 5 | 23 |
| 15 | [15 · Cyprus](15.md) | 2028 | friendly | away | 5-3-2 | 2–0 | 2–1 | 5–3 | 5 | 22 |
| 16 | [16 · Finland](16.md) | 2028 | friendly | home | 5-3-2 | 0–0 | 0–1 | 0–6 | 1 | 14 |
| 17 | [17 · Hungary](17.md) | 2028 | friendly | away | 5-3-2 | 0–2 | 1–2 | 3–6 | 2 | 18 |
| 18 | [18 · Austria](18.md) | 2028 | friendly | home | 5-3-2 | 0–1 | 0–1 | 0–4 | 3 | 17 |
| 19 | [19 · Eire](19.md) | 2028 | friendly | home | 5-3-2 | 0–1 | 0–1 | 4–2 | 2 | 17 |
| 20 | [20 · Denmark](20.md) | 2028 | friendly | home | 4-4-2 | 0–1 | 0–1 | 3–3 | 3 | 23 |
| 21 | [21 · England](21.md) | 2028 | friendly | home | 5-3-2 | 0–3 | 1–3 | 2–8 | 3 | 18 |
| 22 | [22 · Malta](22.md) | 2030 | friendly | home | 4-4-2 | 0–0 | 1–1 | 4–2 | 5 | 26 |
| 23 | [23 · Turkey](23.md) | 2030 | qualifying | home | 5-3-2 | 0–0 | 0–0 | 5–1 | 2 | 15 |
| 24 | [24 · Greece](24.md) | 2030 | friendly | away | 4-4-2 | 0–1 | 0–1 | 3–2 | 5 | 22 |
| 25 | [25 · Wales](25.md) | 2030 | friendly | home | 5-3-2 | 0–0 | 0–0 | 2–6 | 5 | 18 |
| 26 | [26 · France](26.md) | 2030 | qualifying | home | 5-3-2 | 1–0 | 1–0 | 2–8 | 2 | 16 |
| 27 | [27 · Cyprus](27.md) | 2030 | friendly | away | 5-3-2 | 0–0 | 1–0 | 1–4 | 5 | 20 |
| 28 | [28 · Bulgaria](28.md) | 2030 | qualifying | away | 5-3-2 | 0–1 | 0–1 | 2–1 | 2 | 20 |
| 29 | [29 · France](29.md) | 2030 | qualifying | away | 5-3-2 | 0–2 | 0–3 | 2–6 | 2 | 19 |
| 30 | [30 · Turkey](30.md) | 2030 | qualifying | away | 5-3-2 | 1–0 | 2–0 | 3–1 | 2 | 16 |
| 31 | [31 · Bulgaria](31.md) | 2030 | qualifying | home | 5-3-2 | 2–0 | 2–0 | 3–6 | 2 | 15 |
| 32 | [32 · Argentina](32.md) | 2030 | friendly | home | 4-4-2 | 0–1 | 0–2 | 2–7 | 4 | 17 |
| 33 | [33 · Cameroon](33.md) | 2030 | friendly | home | 4-4-2 | 0–1 | 1–2 | 3–5 | 0 | 15 |
| 34 | [34 · Uruguay](34.md) | 2030 | friendly | home | 5-3-2 | 0–2 | 2–2 | 3–8 | 2 | 17 |
| 35 | [35 · Qatar](35.md) | 2030 | friendly | home | 5-3-2 | 1–1 | 2–2 | 3–8 | 4 | 20 |
| 36 | [36 · Yugoslavia](36.md) | 2030 | friendly | away | 5-3-2 | 0–2 | 1–5 | 1–5 | 5 | 20 |
| 37 | [37 · Brazil](37.md) | 2030 | group stage | away | 5-3-2 | 0–0 | 1–0 | 3–7 | 2 | 15 |
| 38 | [38 · Israel](38.md) | 2030 | group stage | away | 4-4-2 | 0–1 | 1–1 | 5–1 | 2 | 28 |
| 39 | [39 · Germany](39.md) | 2030 | group stage | away | 5-3-2 | 1–2 | 1–2 | 2–9 | 2 | 22 |

04   /   Competition record

## Results in context

| Cycle ending | Competition | Played | W / D / L | For | Against |
| --- | --- | --- | --- | --- | --- |
| 2028 | friendly | 15 | 3 / 3 / 9 | 12 | 20 |
| 2028 | qualifying | 6 | 3 / 2 / 1 | 11 | 6 |
| 2030 | friendly | 9 | 1 / 4 / 4 | 8 | 15 |
| 2030 | group stage | 3 | 1 / 1 / 1 | 3 | 3 |
| 2030 | qualifying | 6 | 3 / 1 / 2 | 5 | 4 |

The game awarded two points for a group win. France and Italy both finished on eight in the continental group. France ranked first at +6, Italy second at +5. The table after match 12 was provisional.

**Completed European qualifying group**

![Completed European qualifying group](shots/ec-group.png)

**World Cup qualifying group**

![World Cup qualifying group](shots/31-table.png)

Italy also finished second in World Cup qualifying, with seven points behind France’s nine. This time Italy reached the finals. The 1–0 win over Brazil came with three shots to Brazil’s seven. Evaluate the selection and injury response independently of that score.

Career history records EC · qualifying, WC · group stage.

**Last desk**

![Last desk](shots/final.png)

**End-of-cycle history**

![End-of-cycle history](shots/40-history.png)

The 2031/32 row is the next cycle, with zero played. The manager remained in office. This walkthrough ends at the next European qualifying desk.

05   /   Reading the evidence

## How to audit a choice

Start with the pre-match cards and current score. Check the closest alternatives, then the answer and next stop. A successful readback establishes that the game applied the edit. A goal later in the match cannot tell us whether the edit caused it.

The worker logs original names. Desktop screenshots apply country-specific names to generated players. The lineup shows both next to the stable player ID. The squad screenshot shows the prior desk. The XI table shows the accepted lineup after edits.

Captured offscreen using goal2’s own Qt screens from saved states. Full-time boards use recorded statistics, goals and minutes with a shortened header. These are rendered views, not a continuous screen recording. Rosters may change during the transition to a match.

#### Policy and limits

From match 05 the trainer compared two formations using full card data. Role skills count 70%, energy 20%, fitness 10%, with penalties for mismatched role or foot and low energy. Selection proceeds one post at a time with an incumbent bonus. The sweeper shape requires at least two opposing central forwards and a mean score within three points of the four-back option. The fifth fixture retained the prepared XI.

The trainer reviewed halftime, scheduled pauses around 62 and 76, and game offers. It reserved the last competitive change before 75 except for injury. The usual trigger was a matching natural substitute with a three-cell advantage over a player at eight or below. A card flag eased the threshold. It did not use table scenarios, future events or RNG values to select players. Stops include repeat decisions after edits, defaults and explicit holds.

## Evidence guide

The first four rationales are annotations from the manual walkthrough. Later reasons come from the trainer. Raw scores list away then home. CSV scores show Italy first. Use the fixture and decision number together. The underlying data files, kit and private saves are excluded.

[Controls](controls.jsonl) · [Continental permissions](gates.jsonl) · [World Cup permissions](wc-gates.jsonl) · [Finals lock](late-gates.jsonl) · [Exchange](exchange.json) · [Denmark](denmark.json) · [Greece](red.jsonl) · [Israel](israel.jsonl) · [Alternative paths](forks)

[History after 18](shots/18-history.png) · [History after 36](shots/36-history.png) · [Final history](shots/40-history.png) · [Next desk](shots/final.png) · [Rollover](logs/40.jsonl)
