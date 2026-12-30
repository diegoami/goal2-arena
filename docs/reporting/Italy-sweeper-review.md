# Independent review and design brief for Italy’s next experiment

Act as an independent football manager, Goal2 researcher and code reviewer. Read [Italy VI](https://github.com/diegoami/goal2-arena/tree/walkthrough/italy-2046/docs/italy-vi), [the sporting summaries and earlier reports in issue 1](https://github.com/diegoami/goal2-arena/issues/1) and the trainer source. If the GitHub view is truncated, use an authorized checkout of diegoami/goal2-arena on branch walkthrough/italy-2046. Identify evidence you could not inspect. Deliver advice and an implementation plan only. Do not edit GitHub or play more matches during this review.

## The next experiment is already chosen

Repeat Italy’s 2046 World Cup campaign on a private copy of the exact authorized 2046 opening desk used in Report VI. Verify the starting fingerprint against verification.json. If the save is missing, identify it and explain the limitation. Never recreate the save from logs. Keep the original continuation separate. Restore the same pre-campaign memory, excluding all later 2046 knowledge. Do not reroll losses or force qualification. The fixture sequence, opponents and outcomes can diverge.

Require man-to-man team marking and a free sweeper throughout. Test five at the back as the primary formation, with one sweeper behind two centre-backs and a left and right back. Prefer 5-3-2. Consider 5-4-1 when the extra midfielder helps cover the opponent or protect a lead. Keep the back five in both, including when chasing a goal. No 4-4-2, zonal fallback or automatic move of the sweeper into midfield. Treat the proposed benefit of five defenders as a hypothesis. Report VI already opened every match man-to-man, including both 4-4-2 finals matches. Earlier reports sometimes used zonal marking.

## Review the walkthrough before proposing changes

1. Start with a sporting summary. State qualification, group placement, knockout progress and actual tournament finish separately. Italy won the 2046 qualifying group and then finished third in its finals group with one shot in three games. Compare the 2034 and 2036 bronze runs. Do not infer the best formation from the best finish.
2. Inspect real screenshots, fixture pages, CSVs, JSONL and trainer code. Cite match, minute, stop and file for each major claim. Examine games 3–7 and 10, the Hungary warm-up and all three finals games. Find a sound decision in a loss, a suspect decision in a win, a justified hold and an opportunity the trainer missed. Separate what was knowable at the time from the outcome.
3. Audit opponent memory, early attacking changes, defender reassessment and the squad lock. Check whether a change was legal, requested, accepted and still present at the next observation. Verify why the Portugal interval offered so little attacking cover. Distinguish fatigue, position, service and tactics. Challenge the original report where the evidence supports it.

## Design the constrained trainer

Give precise rules and pseudocode with file and function references. Inspect matchup.py, policy.py, cycle.py and learning.py. Enforce the shape in selection and during play. Audit tactical changes, substitutions, injuries, red cards, extra time and the existing spare-defender move. Verify individual posts and the team marking switch at kickoff and each review. Preserve the sweeper as unassigned cover. If the legal controls cannot restore the required shape immediately, record the reason, first legal repair and duration of the exception.

Prioritize opposing forwards and dangerous creators. Aim to assign every eligible outfielder except centre-backs and sweepers. Prefer mirrored lanes, for example Italy’s right midfielder against the opposing left-back. Keep strikers free where possible. Count available markers explicitly. A 5-3-2 with a free sweeper and two free strikers leaves seven markers. Explain when to choose 5-4-1, whom to leave free when short, and how to repair coverage without quietly abandoning the experiment.

Define role suitability, natural positions, footedness, fitness and bench depth. Require cover for the sweeper and fresh attacking alternatives before the finals lock. Explain how Italy will create chances with five defenders. Propose at least three opponent-specific counters and give a trigger, trade-off, reversal condition and observation that would count against each. Include stand ground, pressing, offside traps and a shot drought. Use only human-visible information and legal controls.

## Deliverables

Rank five implementation changes with risks and acceptance tests. Write three alternative decision-log entries grounded in actual matches. Specify one unattended end-to-end repeat with no lineup or tactical prompts. Preserve the other Report VI policies where possible, and document unavoidable differences. The future walkthrough must open with the sporting summary in both GitHub Markdown and the offline journal. Publish actual screenshots, decisions, role maps, marking gaps, switch verification, exceptions and separate qualifying, finals and friendly records in goal2-arena, linked from issue 1.

End with a later comparison plan for Report VI, man-to-man with a mandatory sweeper but flexible defence size, and man-to-man with sweeper and five defenders. Explain which comparisons isolate each choice, how to handle randomness and divergent opponents, and what evidence would make you reject the five-back hypothesis. A single repeat establishes coverage and feasibility only. Do not launch large experiments.
