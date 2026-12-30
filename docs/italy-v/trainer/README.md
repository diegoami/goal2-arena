# Italy V · opponent-aware trainer

This is a career driver for Italy, separate from the static benchmark in the repository root. Start at the first qualifying desk of a European cycle. It will try to play the European Championship season, stopping at the next season boundary, dismissal or a safety limit of 65 advances through managed fixtures. It never forces qualification.

## Local use

Use a fresh private output directory outside this repository. Supply a native Italy desktop save with authorized data, the matching desktop kit and the same PyPy 3.11 environment as arena.py. This version targets goal2 commit 32d041db90d19c3b0a58e5d273b966d5e6a5c29e and the runner from d85dda01772e8494c740dc3361d9ec7950da3326. Use absolute paths.

```bash
export PYTHONPATH="/path/to/goal2:/path/to/goal2-arena"
export PYTHONHASHSEED=0
cd /path/to/goal2-arena/docs/italy-v/trainer
pypy3.11 test_policy.py
pypy3.11 run.py --save /path/to/italy.native.g2game \
  --goal-dat /path/to/GOAL.DAT --library /path/to/libgoal2_kit.so \
  --out /path/to/fresh-run
```

The launcher prepares a private initial checkpoint and writes the target season. Add `--prepare-only` to stop there. In the run directory, `KIT=/absolute/path/to/libgoal2_kit.so pypy3.11 /absolute/path/to/trainer/cycle.py N` resumes at fixture N from checkpoint N−1. Use only a verified checkpoint after the last completed round. Do not retry a completed result. Local files in states and private contain game snapshots. Keep them out of source control. The logs capture decisions, preview cards, switches, event responses and round results.

## What changed in 2044

Report IV supplied the opening checkpoint. The driver stops on reaching season 9. The launcher writes the equivalent relative limit for any other European opening desk. This is the only run configuration change in the published driver.

At a goal by the opposition, capture the last observed explicit marker. Apply a penalty of 8 to that pairing for one goal, 22 for two or more, until full time. At each settled review solve the whole map again. A switch may leave a more dangerous gap, so holding is legal. No player receives a permanent downgrade. The live alert can omit the own goal flag. An Italian scorer then has no matching opponent or prior marker, so the review produces no penalty. A missing scorer bypasses the rule. A named scorer can still benefit from a set piece, error elsewhere or chance.

The threat and reassess entries in logs are observations and proposals. Compare subsequent mark_check and board entries for confirmation. compare.py is a post-match analysis utility for this report. It also needs the private stopped packets and display-name maps. It verifies the recorded recommendation and removes the penalty on the same view to isolate its contribution to that choice. It never simulates another match outcome.

- **matchup.py** reads the opponent’s visible settings, builds marking maps and scores formations. The solver assigns unique targets to eligible players with a preference for mirrored lanes. Goalkeepers, sweepers and central forwards are excluded as Italian markers. Opposing central defenders, sweepers and the keeper are left free.
- **policy.py** handles desk exchanges, standings, shape definitions and live statistics. **cycle.py** handles selection, tactics, decision order and substitutions. **capture.py** records evidence and persists checkpoints.
- **clock_only.py** is specific to the pinned worker source. It installs an in-process adapter which retains minutes in place of pitch render frames for the trainer. No source file in goal2 is modified. Review this adapter before changing versions.
- **test_policy.py** checks switch responses across 256 masks, three standings objectives and two aerial conditions, plus formation sizes, mirrored assignments and a missing marker. These are decision tests. They say nothing about win probabilities.

This prototype is limited to one managed side and the standard 20-player squad. It uses a greedy XI for each shape and a fixed reserve-role order. It reads team switches at each review. Individual overrides, fresh injuries and substitutions can leave a different effective setup. A requested mark is recorded as confirmed only when visible. Game-generated automatic marking can still operate when an explicit target is absent.
