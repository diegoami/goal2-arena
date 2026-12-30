# Italy VI · opponent-aware trainer

This is a career driver for Italy, separate from the static benchmark in the repository root. Start at the first qualifying desk of a World Cup campaign. It will try to play the World Cup season, stopping at the next season boundary, dismissal or a safety limit of 65 advances through managed fixtures. It never forces qualification.

## Local use

Use a fresh private output directory outside this repository. Supply a native Italy desktop save with authorized data, the matching desktop kit and the same PyPy 3.11 environment as arena.py. This version targets goal2 commit 32d041db90d19c3b0a58e5d273b966d5e6a5c29e and the runner from d85dda01772e8494c740dc3361d9ec7950da3326. Use absolute paths.

```bash
export PYTHONPATH="/path/to/goal2:/path/to/goal2-arena"
export PYTHONHASHSEED=0
cd /path/to/goal2-arena/docs/italy-vi/trainer
pypy3.11 test_policy.py
pypy3.11 test_learning.py
pypy3.11 run.py --save /path/to/italy.native.g2game \
  --goal-dat /path/to/GOAL.DAT --library /path/to/libgoal2_kit.so \
  --out /path/to/fresh-run
```

The launcher prepares a private initial checkpoint and writes the target season. Add `--prepare-only` to stop there. In the run directory, `KIT=/absolute/path/to/libgoal2_kit.so pypy3.11 /absolute/path/to/trainer/cycle.py N` resumes at fixture N from checkpoint N−1. Use only a verified checkpoint after the last completed round. Do not retry a completed result. Local files in states and private contain game snapshots. Keep them out of source control. The logs capture decisions, preview cards, switches, event responses and round results.

## What changed in 2046

The launcher loads the bundled memory.json only for the same checkpoint that closed Report V. Other careers start without those historical pairings. New match records accumulate within each run. Keep the memory file, end-season.txt and earlier logs with the private checkpoints to resume. The driver stops when the calendar moves to the next season or the manager loses the job.

* learning.py matches previous meetings by country and both players by identifier and original card name. It keeps three meetings. A goal with a named marker in the prior view costs the pair six assignment points from reports IV–V or ten in this campaign, up to 15. Equal names do not guarantee identity. Substitutes without a pre-match card can be absent from memory.
* After goals by two different players previously assigned to the same marker, his score falls by 15 against posts 9–13 or four elsewhere. He becomes a priority for replacement. A single goal already costs the pair eight, rising to 22 after two against that pairing. The history penalty is additive. None is a finding of fault.
* The added 52-minute review and early attack option respond to deficits and chance droughts. Consider one such exchange per match when at least two substitutions remain. Require a natural replacement with at least as much energy and a role score difference plus 1.5 times the energy gain of at least −6. Injuries take priority. Cross-assignment and early attack candidates start on 65 and 35 respectively, plus that adjusted gain. The existing fatigue option competes with them. Check the actual choice when the bench opens.
* initiatives.py exports remembered pairings, bench decisions and same-view comparisons. windows.py measures waits. impact.py checks whether the chosen pair also met ordinary substitution thresholds and counts later shots. compare.py needs private worker views to reproduce preferences. These utilities read the current run directory. The CSVs and public logs allow review without the private game data. For the original memory seed see memory.json and learning.memo. The builder expects the previous two walkthroughs in sibling fourth and fifth directories.

- **matchup.py** reads the opponent’s visible settings, builds marking maps and scores formations. The solver assigns unique targets to eligible players with a preference for mirrored lanes. Goalkeepers, sweepers and central forwards are excluded as Italian markers. Opposing central defenders, sweepers and the keeper are left free.
- **policy.py** handles desk exchanges, standings, shape definitions and live statistics. **cycle.py** handles selection, tactics, decision order and substitutions. **capture.py** records evidence and persists checkpoints.
- **clock_only.py** is specific to the pinned worker source. It installs an in-process adapter which retains minutes in place of pitch render frames for the trainer. No source file in goal2 is modified. Review this adapter before changing versions.
- **test_policy.py** checks switch responses across 256 masks, three standings objectives and two aerial conditions, plus formation sizes, mirrored assignments and a missing marker. These are decision tests. They say nothing about win probabilities.

This prototype is limited to one managed side and the standard 20-player squad. It uses a greedy XI for each shape and a fixed reserve-role order. It reads team switches at each review. Individual overrides, fresh injuries and substitutions can leave a different effective setup. A requested mark is recorded as confirmed only when visible. Game-generated automatic marking can still operate when an explicit target is absent.
