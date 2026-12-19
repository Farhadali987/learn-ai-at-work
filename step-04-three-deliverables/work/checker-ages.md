# Checker: figures.csv — ages recomputed as of 2026-11-02

Source: `step-04-three-deliverables/work/claude/figures.csv` · as-of date 2026-11-02 · 40 lines (39 banded + 1 disputed line).

**Rule applied:** `days_overdue = max(0, 2026-11-02 − due_date)`. Band from days: 0 → not yet due, 1–30, 31–60, 61–90, >90 → over 90. A line whose recorded `age_band` is `disputed` stays `disputed` (held out of the bands) regardless of its days.

## days_overdue — recomputed vs recorded

All 40 lines: recorded `days_overdue` matches the recompute from `due_date`.

| Sample | invoice_no | due_date | recorded days | recomputed days |
| :--- | :--- | :--- | ---: | ---: |
| oldest | INV-4141 | 2026-08-22 | 72 | 72 |
| 31–60 top | INV-4161 | 2026-09-05 | 58 | 58 |
| 1–30 bottom | INV-4245 | 2026-10-31 | 2 | 2 |
| not yet due | INV-4247 | 2026-11-04 | 0 | 0 |
| disputed | INV-4199 | 2026-09-30 | 33 | 33 |

## age_band — expected vs recorded

All 40 lines: recorded `age_band` matches the band implied by the recomputed days; the disputed line (INV-4199) is correctly held out of the numeric bands.

- **61-90:** 1 line (INV-4141, 72 days) ✓
- **31-60:** 3 lines (INV-4161 58d, INV-4193 38d, INV-4196 37d) ✓
- **1-30:** 11 lines (29d, 29d, 19d, 17d, 16d, 15d, 9d, 8d, 5d, 5d, 2d) ✓
- **not yet due:** 24 lines (all 0 days) ✓
- **over 90:** 0 lines ✓
- **disputed:** 1 line (INV-4199, 33d) ✓ — held out of bands as required

## Review

- **days_overdue: PASS** — 40/40 recorded values equal `max(0, 2026-11-02 − due_date)`. No line rounds up, and no future-due line shows a positive count.
- **age_band: PASS** — 40/40 bands are consistent with their recomputed days; the boundary cases fall on the right side (e.g. 30d would be 1–30, 31d would be 31–60; here 37d/38d sit in 31–60 and 29d sits in 1–30).
- The disputed line's 33 days is arithmetically correct and is deliberately excluded from the band totals, matching the settlement step.
- This report is read-only: it did not modify `figures.csv` and did not fix anything.
