# Step 13: Brief 03 — Invoices falling due this week

## Brief (step 13 instruction 3, item 3)

From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.

## Result

| Customer | Invoice | Amount | Due date |
|----------|---------|--------|----------|
| C016 Bluebell Tea House | INV-4247 | 50.50 | 2026-11-04 |
| C026 Corner Cup Coffee Co. | INV-4251 | 818.52 | 2026-11-06 |

**Total: 869.02**

Source: step-04-three-deliverables/work/claude/figures.csv, rows where due_date is between 2026-11-02 and 2026-11-06 inclusive and amount_open > 0 (open invoices only).

## Self-check (step 13 instruction 3, check prompt)

- Did I use only the files named? Yes — only step-04-three-deliverables/work/claude/figures.csv.
- Name each figure's source: INV-4247 amount_open 50.50 and due date 2026-11-04 from figures.csv row INV-4247; INV-4251 amount_open 818.52 and due date 2026-11-06 from figures.csv row INV-4251.
- Is anything a guess? No — both invoices are read directly from figures.csv.
- Did I change any file I didn't ask for? No.

I also re-added the total: 50.50 + 818.52 = 869.02 ✓
