# Publishing Italy results

Use the opening of the latest Italy report as the model. Put the football outcome before policy analysis and implementation counts. For each campaign, cross-check the fixture log against the qualifying table, finals table and career history. State explicitly which team advanced or eliminated Italy when known. Distinguish a qualifying group from a finals group, and a group placing from a tournament medal.

Copy the prior report’s sport.json into the new folder. Update the headline and all season entries using the verified standings. The generator reads the scores and records from results.csv, with two points per win. Use a short note for a missing final table, extra time, shootout or unusual tiebreak. Check that the recorded totals agree with the game. Keep both report formats together.

Run this after producing the Markdown and HTML and before creating any archives. Replace the example path with the new folder.

```sh
python3 docs/reporting/summary.py docs/italy
python3 docs/reporting/summary.py --check docs/italy*
```

The check fails on missing or stale summaries and mismatched season lists. It cannot verify prose against game screenshots. Open the match links, check the positions, then publish the updated branch and link the report at the top of issue #1.
