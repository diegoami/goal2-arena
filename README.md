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
