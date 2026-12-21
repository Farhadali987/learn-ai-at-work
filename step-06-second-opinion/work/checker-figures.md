# Checker: figures.csv vs bank-summary.md — 2026-11-02

Source A: `step-04-three-deliverables/work/claude/figures.csv` (40 regular + 1 disputed line)
Source B: `step-06-second-opinion/work/bank-summary.md` (Round 2)

| Figure | Source A (CSV) | Source B (Summary) | Match? |
| :--- | ---: | ---: | :--- |
| Total open receivables | 36,878.25 | 36,878.25 | **PASS** |
| Not yet due | 18,028.55 | 18,028.55 | **PASS** |
| 1–30 days past due | 12,441.91 | 12,441.91 | **PASS** |
| 31–60 days past due | 3,908.97 | 3,908.97 | **PASS** |
| 61–90 days past due | 1,414.76 | 1,414.76 | **PASS** |
| Over 90 days past due | 0.00 | 0.00 | **PASS** |
| In dispute | 1,084.06 | 1,084.06 | **PASS** |
| Total overdue (incl. disputed) | 18,849.70 | 18,849.70 | **PASS** |
| Banded overdue total | 17,765.64 | 17,765.64 | **PASS** |
| Largest customer (C001) | 10,211.79 | 10,211.79 | **PASS** |
| Largest overdue (INV-4224) | 3,037.99 | 3,037.99 | **PASS** |
| Oldest overdue (INV-4141) | 1,414.76 | 1,414.76 | **PASS** |

## Review

All 12 key figures in the summary match the checked `figures.csv` exactly. The summary correctly distinguishes between the banded overdue total (17,765.64) and the total past due date including the disputed line (18,849.70).

No figures were rounded, estimated, or retyped with errors.

**Result: PASS**
