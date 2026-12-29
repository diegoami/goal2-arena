# goal2-arena

Run goal2 careers headlessly to compare squad and tactics policies. The arena uses goal2's season worker and its existing match engines. It drives Play and the match decisions without Qt.

## Run Italy trials

Use the PyPy 3.11 interpreter configured for a local goal2 checkout. Point PYTHONPATH at that checkout. Supply your own authorized GOAL.DAT or a DOSBox-X save at the manager desk. The runner was built against goal2 commit `32d041db90d19c3b0a58e5d273b966d5e6a5c29e`.

```sh
export PYTHONPATH=/path/to/goal2 PYTHONHASHSEED=0
pypy3.11 arena.py --goal-dat /path/to/GOAL.DAT --jobs 3 --out results-italy.json
```

By default, this creates three Italy careers using different startup clocks and compares each profile over two managed matches. Every profile in a trial starts from the same state and must reach the same fixtures. To compare existing careers, repeat `--save PATH` for each starting save. Use `--clock ISO_DATETIME` to choose fresh career starts, `--year` to choose the season and `--country` for another nation. Add `--library PATH` to use the verified goal2rust library and its adjacent JSON build record. Without it, matches use PyPy.

The results contain each trial's fixture IDs, confirmed XI, selected edits, score, engine, and a leaderboard ordered by three points for a win and one for a draw, then goal difference and goals scored. Those are comparison points across all played matches. Clocks derived from one game dataset are experimental starting conditions. A small sample is useful for shortlisting strategies. Retest a leading profile on fresh starts or later fixtures before relying on it.

## Compare formations and styles

`italy-formations.json` holds the assistant's squad selection fixed and compares a wide 4-4-2 with short or direct passing, a wide 4-3-3 defending the full pitch, a short-passing 4-2-3-1, a 3-5-2 sweeper setup with three marking policies, and a compact 5-3-2 with quick long passing. It also includes the previous offside-trap winner as a benchmark.

```sh
pypy3.11 arena.py --goal-dat /path/to/GOAL.DAT --library /path/to/libgoal2_kit.so \
  --profiles italy-formations.json --jobs 3 --out results-formations.json
```

The `formation` field assigns the current eleven to eleven position codes. It runs after squad selection and eligibility changes, then the runner verifies the posts the game accepted before kickoff. The assignment favors the players' club roles and avoids wrong-footed flank assignments where possible. Exact post assignments by player ID can use `positions` instead. Goal2 counts the wide forwards (wingers) as midfielders on its team panel, so its label for the wide 4-3-3 and 4-2-3-1 is 4-5-1. The report records the full position codes.

| Area | Position codes |
|---|---|
| Goal | 0 goalkeeper |
| Defence | 1 sweeper, 2 centre-back, 3 left-back, 4 right-back |
| Midfield | 5 defensive, 6 central, 7 left, 8 right, 9 attacking |
| Attack | 10 left winger, 11 right winger, 12 centre-forward, 13 striker |

## Test Italy's 4-4-2 defensive settings and player pool

`italy-442-defence.json` crosses half/full pitch, sag back/stand ground, and play safe/offside trap. It repeats all eight combinations for the in-game assistant's squad selection and for the arena's natural-position pool selection. Both use the same wide short-passing 4-4-2.

```sh
pypy3.11 arena.py --goal-dat /path/to/GOAL.DAT --library /path/to/libgoal2_kit.so \
  --profiles italy-442-defence.json --matches 1 --jobs 3 --out results-442-defence.json
```

The `natural-pool` selector includes the available squad, bench, and pool. Each player must match the club position and the game's flank-footedness check. Within each position the selector ranks goalkeepers by keeping and kicking and outfielders by the sum of their non-keeping skill ratings. It breaks ties by energy and then player ID. The report lists each pool promotion and verifies that the chosen XI started in their natural positions. This is one selection policy to compare with the game's assistant. Both lineups are evaluated with the same fixture starts.

For a tactics-only comparison, keep the selection policy fixed and compare the same starting fixture states. For a selection comparison, run both policies over the same settings. Increase the number and variety of independent starting states for close results. FM-Arena publishes the match count, scoring statistics, and home/away splits by match-engine patch. FM Scout benchmarks the same fixtures across clubs of different strengths and reports sampling uncertainty. [FM-Arena results](https://fm-arena.com/tactic-testing/aggregators/16/) · [FM Scout testing method](https://www.fmscout.com/tac/tests)

### Run a full national-team cycle

```sh
pypy3.11 arena.py --goal-dat /path/to/GOAL.DAT --library /path/to/libgoal2_kit.so \
  --profiles italy-442-defence.json --clock 2000-10-04T18:00:00 \
  --full-cycle --jobs 4 --out results-italy-cycle.json
```

Full-cycle mode starts each policy from the same fresh stage-2 desk. It stops at stage 2 of the next four-year cycle, after the continental championship and World Cup, or records a genuine sacking as an early endpoint. Qualifying and finals results decide which later fixtures are available. The report retains the game's competition history and honours alongside match totals and shootouts. Match points alone can reward policies for playing more games, so full-cycle results retain competition outcomes for comparison. Add more startup clocks to replicate the campaign.

The pool selector re-evaluates availability before each fixture and uses the selected squad during locked finals. If it runs out of natural options, it fills the XI from eligible players and records who was assigned outside his club position or on the wrong flank. Full-cycle runs write one result file per completed or sacked campaign in the output's adjacent `-cycles` directory.

## Pick the squad and tactics

`italy.json` compares the saved lineup, goal2's own assistant selection, the assistant with the offside trap enabled, and the assistant with an eligible defender assigned to the first available opposing forward.

To make manual choices, inspect the first fixture. The output shows each player's ID, position, availability, and player card ratings for the starting XI, bench, pool, and opposing XI.

```sh
pypy3.11 arena.py --save /path/to/italy.sav --inspect
```

Create a JSON file of named policies and pass it with `--profiles`. For example:

```json
{
  "my-italy": {
    "swaps": [[305, 2621]],
    "tactics": {"7": true},
    "marking": {"303": 405}
  }
}
```

The numbers are example player IDs. Use IDs from your fixture's squad, pool and opponents. Each swap is `[outgoing, incoming]`; manual swaps apply at the first fixture of each trial. Use `"squad": "assistant"` to apply the in-game assistant at the starting boundary. Set `positions` or `own_tactics` for explicit player edits. Use `"mark_forward": true` to select an eligible marker and target from each live fixture. Use `0` as a marking target to protect a zone.

The team tactic IDs follow goal2's match API. Each row gives the options for `false` and `true`.

| ID | False | True |
|---|---|---|
| 1 | Stay back | Push forward |
| 2 | Keep ball | Quick pass |
| 3 | Short passing | Long passing |
| 4 | Avoid injury | Go in hard |
| 5 | Half pitch | Full pitch |
| 6 | Sag back | Stand ground |
| 7 | Play safe | Offside trap |
| 8 | Zonal | Man to man |

Run the bot with a chosen strategy by adding `--profile NAME`. A run plays the requested number of matches with that policy. For pre-match eligibility it tries the first available same-position reserve, looking on the bench before the pool, and records the swap. During play it uses the game's current set-piece taker and lets optional substitution prompts expire. It records scores and edits for review.

Original files, saves, and generated reports stay outside Git. This project ships the experiment runner and example configuration.
