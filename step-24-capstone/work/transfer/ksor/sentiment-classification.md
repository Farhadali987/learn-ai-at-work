# KSoR: Sentiment Classification Rules

| | |
| --- | --- |
| Version | 1.0 |
| Status | Draft |
| Owner | [Your Name] |
| Approver | [Your Name] |
| Source | `work/transfer/brief.md` |

## Rule
Each response is classified by its overall_satisfaction score:
- **Positive:** overall_satisfaction ≥ 4
- **Mixed:** overall_satisfaction = 3
- **Negative:** overall_satisfaction ≤ 2

The sentiment split is the count of responses in each category. The three counts must sum to the total number of valid responses (20).

## Evidence
Brief §Format (Sentiment split).

## Takedown
Remove this file and any worker memory that references these classification rules.
