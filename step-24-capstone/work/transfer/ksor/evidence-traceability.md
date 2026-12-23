# KSoR: Evidence and Traceability Rules

| | |
| --- | --- |
| Version | 1.0 |
| Status | Draft |
| Owner | [Your Name] |
| Approver | [Your Name] |
| Source | `work/transfer/brief.md` |

## Rule
Every figure, theme, and quote in the output must be traced to its source in the evidence table at the end of the output file:
- Format: `survey-responses.csv line N` where N is the CSV line number (line 2 = first data row).
- For score averages: trace to the set of lines used (e.g., "lines 2–21").
- For theme counts: list the farmer_ids and their line numbers.
- For quotes: the exact line number of the quoted farmer_id.
- Any claim that cannot be traced is marked "unverified" and must not be presented as verified.

The evidence table is required; an output without it fails the review contract.

## Evidence
Brief §Format (Evidence table), §Constraints ("Every claim must trace to a row in the CSV").

## Takedown
Remove this file and any worker memory that references these traceability rules.
