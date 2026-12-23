# KSoR: Quote Verification Rules

| | |
| --- | --- |
| Version | 1.0 |
| Status | Draft |
| Owner | [Your Name] |
| Approver | [Your Name] |
| Source | `work/transfer/brief.md` |

## Rule
Every quote in the output must:
- Appear verbatim in the `comment` field of the cited `farmer_id` in `survey-responses.csv`.
- Be traced to the exact line number in the CSV (line 2 = first data row).
- Not be paraphrased, trimmed, or altered in any way.

If a verbatim quote cannot be found for a theme, that theme cannot be included.

## Evidence
Brief §Format (Top three themes), §Constraints ("Quote farmers' comments exactly as written").

## Takedown
Remove this file and any worker memory that references these quote rules.
