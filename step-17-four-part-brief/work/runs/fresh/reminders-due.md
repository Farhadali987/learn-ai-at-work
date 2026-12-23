# Stage 3: Reminders Due — Drafts

- **As of:** Monday 2 November 2026
- **Sources:** `aged-debt.md` (stage 2), `copperleaf/customers.csv` (names), `copperleaf/policies/credit-and-collections-policy.md` §5.1/§5.2/§6.2
- **Rule:** reminders are drafted for the two email stages of 5.1 only — the 7-day friendly reminder and the 21-day second reminder with a statement of the account. The 35-day phone call, the 45-day final notice and the 60-day hold are a person's work (§5.1's "Who" column), not reminder drafts. No draft for an invoice that is paid, credited or disputed (5.2, 6.2). Nothing is sent (5.3).

**Control totals: 7 drafts, 8,976.72** (7 lines; amounts re-added by a person against the ledger rows).

## 7-day friendly-reminder drafts (5.1: "Friendly reminder email")

| # | Customer | Invoice | Amount open | Ledger rows checked | Draft (from the approved 7-day template) |
| --- | --- | --- | --- | --- | --- |
| 1 | Seven Bridges Hostel | INV-4217 | 341.14 | `invoices` INV-4217 (C030, 341.14 open, due 2026-10-14, 19 days overdue) | "A friendly reminder that invoice INV-4217 for 341.14 was due on 14 October 2026. Please arrange payment, or get in touch if you would like to discuss a payment plan." |
| 2 | Maple Court Care Home | INV-4221 | 1,487.44 | `invoices` INV-4221 (C024, 1,487.44 open, due 2026-10-17, 16 days overdue) | "A friendly reminder that invoice INV-4221 for 1,487.44 was due on 17 October 2026. Please arrange payment, or get in touch if you would like to discuss a payment plan." |
| 3 | Westgate College Catering | INV-4224 | 3,037.99 | `invoices` INV-4224 (C019, 3,037.99 open, due 2026-10-18, 15 days overdue) | "A friendly reminder that invoice INV-4224 for 3,037.99 was due on 18 October 2026. Please arrange payment, or get in touch if you would like to discuss a payment plan." |
| 4 | Westgate College Catering | INV-4231 | 941.00 | `invoices` INV-4231 (C019, 941.00 open, due 2026-10-24, 9 days overdue) | "A friendly reminder that invoice INV-4231 for 941.00 was due on 24 October 2026. Please arrange payment, or get in touch if you would like to discuss a payment plan." |
| 5 | Fig & Honey Patisserie | INV-4234 | 187.61 | `invoices` INV-4234 (C025, 187.61 open, due 2026-10-25, 8 days overdue) | "A friendly reminder that invoice INV-4234 for 187.61 was due on 25 October 2026. Please arrange payment, or get in touch if you would like to discuss a payment plan." |

## 21-day second-reminder drafts (5.1: "Second reminder, with a statement of the account")

| # | Customer | Invoice | Amount open | Ledger rows checked | Draft (from the approved 21-day template, with statement attached) |
| --- | --- | --- | --- | --- | --- |
| 6 | Pocket Espresso Bar | INV-4206 | 129.15 | `invoices` INV-4206 (C009, 129.15 open, due 2026-10-04, 29 days overdue) | "Our records show invoice INV-4206 for 129.15, due 4 October 2026, is still open. Attached is a statement of the account. Please arrange payment or contact us to discuss a payment plan." |
| 7 | Harbourline Hotels Group | INV-4207 | 2,852.39 | `invoices` INV-4207 (C001, 2,852.39 open, due 2026-10-04, 29 days overdue) | "Our records show invoice INV-4207 for 2,852.39, due 4 October 2026, is still open. Attached is a statement of the account. Please arrange payment or contact us to discuss a payment plan." |

## Excluded, and why (5.2, 6.2)

| Invoice | Stage in aged-debt.md | Why no reminder draft |
| --- | --- | --- |
| INV-4220 (Riverside Deli, 495.46) | 7-day, 17 days overdue | **Confirmed paid** — `corrections.csv` row 5 (Ben, by phone): PAY-9037 applies in full. 5.2: "never sent for an invoice that has been paid" |
| INV-4199 (Brickyard Bistro, 1,084.06) | Disputed, 33 days overdue | **Disputed** — 6.2: "Reminders stop for a disputed invoice until the dispute is settled" |

## Not a reminder — out of stage 3's scope (5.1's "Who" column)

| Invoice | What it actually needs | Policy |
| --- | --- | --- |
| INV-4196 (Pocket Espresso, 210.07, 37 days) | **35-day phone call** by the Credit Controller — a person, not a draft | §5.1 row 3 |
| INV-4193 (Harbourline, 2,583.78, 38 days) | **35-day phone call** by the Credit Controller | §5.1 row 3 |
| INV-4161 (Harbourline, 1,115.12, 58 days) | **45-day final notice**: Credit Controller drafts, Finance Manager signs and sends | §5.1 row 4, §11 |
| INV-4141 (Harbourline, 1,414.76, 72 days) | **Hold trigger met** (4.1: any invoice more than 60 days overdue): CC proposes, FM approves, Owner told same day (limit above 10,000) | §4.1, §4.3 |

---

**Done-when check for this stage:** 7 lines, 8,976.72; no draft for a paid or disputed invoice; every amount equal to the ledger row; every draft from the stage's approved template. **Nothing is sent (5.3) and no source file is changed** — the next reader is Rosa or Ben, who read and send each draft themselves.
