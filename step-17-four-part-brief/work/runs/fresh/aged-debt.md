# Stage 2: Open Invoices Aged

- **As of:** Monday 2 November 2026
- **Sources:** `copperleaf/invoices.csv` (ledger), `step-04-three-deliverables/work/claude/figures.csv` (checked step 4 figures — the control this stage must match), `copperleaf/customers.csv` (names), `step-09-month-end-setup/work/month-end/corrections.csv` (confirmed applications)
- **Rule:** an open ledger invoice drops off this list only when a confirmed or exactly-matched week-44 application covers it (that is how the checked step 4 figures were built). Days overdue counted from the due date to 2 November.

**Control totals: 40 lines — 35,794.19 banded + 1,084.06 disputed = 36,878.25** (matches the checked step 4 total exactly, `checker-figures.md`).

## Aged-debt lines

| Customer | Invoice | Days overdue | Amount open | 5.1 stage (policy §5.1) |
| --- | --- | --- | --- | --- |
| **61–90 band — hold trigger (4.1: "any invoice is more than 60 days overdue")** | | | | |
| Harbourline Hotels Group | INV-4141 | 72 | 1,414.76 | Past 60: account on hold (§4), not a reminder |
| **31–60 band** | | | | |
| Harbourline Hotels Group | INV-4161 | 58 | 1,115.12 | 45-day final-notice stage (5.1) |
| Harbourline Hotels Group | INV-4193 | 38 | 2,583.78 | 35-day phone-call stage (5.1) |
| Pocket Espresso Bar | INV-4196 | 37 | 210.07 | 35-day phone-call stage (5.1) |
| **1–30 band** | | | | |
| Pocket Espresso Bar | INV-4206 | 29 | 129.15 | 21-day second-reminder stage (5.1) |
| Harbourline Hotels Group | INV-4207 | 29 | 2,852.39 | 21-day second-reminder stage (5.1) |
| Seven Bridges Hostel | INV-4217 | 19 | 341.14 | 7-day friendly-reminder stage (5.1) |
| Riverside Deli | INV-4220 | 17 | 495.46 | 7-day stage — **but confirmed paid by PAY-9037 (corrections.csv, Ben by phone); excluded from reminders per 5.2** |
| Maple Court Care Home | INV-4221 | 16 | 1,487.44 | 7-day friendly-reminder stage (5.1) |
| Westgate College Catering | INV-4224 | 15 | 3,037.99 | 7-day friendly-reminder stage (5.1) |
| Westgate College Catering | INV-4231 | 9 | 941.00 | 7-day friendly-reminder stage (5.1) |
| Fig & Honey Patisserie | INV-4234 | 8 | 187.61 | 7-day friendly-reminder stage (5.1) |
| Morning Tide Coffee | INV-4237 | 5 | 202.72 | Not yet on the 5.1 schedule (under 7 days) |
| Harbourline Hotels Group | INV-4238 | 5 | 2,245.74 | Not yet on the 5.1 schedule (under 7 days) |
| Fig & Honey Patisserie | INV-4245 | 2 | 521.27 | Not yet on the 5.1 schedule (under 7 days) |
| **Not yet due (due dates in November)** | | | | |
| Bluebell Tea House | INV-4247 | 0 | 50.50 | Not yet due (50.49 of 100.99 paid by PAY-9035; remainder open) |
| Corner Cup Coffee Co. | INV-4251 | 0 | 818.52 | Not yet due |
| The Lantern Room | INV-4262 | 0 | 1,245.69 | Not yet due |
| Station Square Kiosks | INV-4265 | 0 | 474.49 | Not yet due |
| Westgate College Catering | INV-4266 | 0 | 720.54 | Not yet due |
| Ember Grill House | INV-4268 | 0 | 471.09 | Not yet due |
| Morning Tide Coffee | INV-4269 | 0 | 429.66 | Not yet due |
| Station Square Kiosks | INV-4270 | 0 | 522.36 | Not yet due |
| Little Fern Café | INV-4271 | 0 | 431.80 | Not yet due |
| The Lantern Room | INV-4272 | 0 | 1,614.43 | Not yet due |
| Riverside Deli | INV-4273 | 0 | 412.23 | Not yet due |
| Morning Tide Coffee | INV-4274 | 0 | 537.74 | Not yet due |
| Saltmarsh Inn | INV-4275 | 0 | 2,157.01 | Not yet due |
| Peppercorn Noodle Bar | INV-4276 | 0 | 596.28 | Not yet due |
| Quarry Lane Café | INV-4277 | 0 | 208.04 | Not yet due |
| Fig & Honey Patisserie | INV-4278 | 0 | 607.15 | Not yet due |
| The Lantern Room | INV-4279 | 0 | 1,974.83 | Not yet due |
| Maple Court Care Home | INV-4280 | 0 | 930.40 | Not yet due |
| Olive & Thyme Kitchen | INV-4281 | 0 | 773.13 | Not yet due |
| The Lantern Room | INV-4282 | 0 | 360.92 | Not yet due |
| Brickyard Bistro | INV-4283 | 0 | 796.19 | Not yet due |
| The Lantern Room | INV-4284 | 0 | 1,289.04 | Not yet due |
| Riverside Deli | INV-4285 | 0 | 236.74 | Not yet due |
| Morning Tide Coffee | INV-4286 | 0 | 369.77 | Not yet due |
| **Disputed — no reminders (6.2)** | | | | |
| Brickyard Bistro | INV-4199 | 33 | 1,084.06 | Disputed; reminders stopped until settled (6.2) |

## Band totals (to be re-added by a person)

| Band | Lines | Total |
| --- | --- | --- |
| 1–30 | 11 | 12,441.91 |
| 31–60 | 3 | 3,908.97 |
| 61–90 | 1 | 1,414.76 |
| Not yet due | 24 | 18,028.55 |
| **Banded subtotal** | **39** | **35,794.19** |
| Disputed | 1 | 1,084.06 |
| **Grand total** | **40** | **36,878.25** |

**Credit-limit watch (4.1):** no account is more than 10 percent over its limit — largest exposure is The Lantern Room, 5,244.78 open against a 7,000 limit (`customers.csv`), and Harbourline 7,965.05 against 25,000. **But** Harbourline's INV-4141 is 72 days overdue, which meets the 4.1 hold trigger on its own (any invoice more than 60 days): CC proposes, Finance Manager approves, and because its limit is above 10,000 the Owner is told the same day (4.3).
