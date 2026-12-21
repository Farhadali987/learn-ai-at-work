# Copperleaf Supply — month-end receivables report (October)

**Run date:** Monday 2 November 2026  
**Inputs:** `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (version 4.0), `work/month-end/corrections.csv` (every row a person confirmed)  
**Made by:** `work/month-end/build_report.py`

## Control totals

| | Amount |
| :--- | ---: |
| Open before payments | 65,832.94 |
| Applied this run (exact matches 25,784.54 + confirmed corrections 3,170.15) | 28,954.69 |
| Open now | 36,878.25 |
| Unallocated | 2,413.22 |

## Totals by band (disputed kept out)

| Band | Total |
| :--- | ---: |
| not yet due | 18,028.55 |
| 1-30 | 12,441.91 |
| 31-60 | 3,908.97 |
| 61-90 | 1,414.76 |
| over 90 | 0.00 |

## Disputed (kept out of the bands, policy 6.2)

| Invoice | Customer | Amount |
| :--- | :--- | ---: |
| INV-4199 | Brickyard Bistro | 1,084.06 |
| **Total disputed** | | **1,084.06** |

## Unallocated payments (policy 8.1 — never applied by guesswork)

| Payment | Payer | Amount held | Reference | Why |
| :--- | :--- | ---: | :--- | :--- |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | invoice already paid — duplicate payment (policy 8.1) |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | payer not in the customer list |
| PAY-9036 | Station Square Kiosks | 120.00 | INV-4242 | part confirmed in corrections.csv (281.05 applied); remainder held (policy 8.1) |
| PAY-9037 | Riverside Deli | 495.46 | OCT STATEMENT | reference does not match an open invoice |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 | reference does not match an open invoice |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 | invoice already paid — duplicate payment (policy 8.1) |
| **Total** | | **2,413.22** | | |

A person contacts these customers within 5 working days (policy 8.2).

## Five largest balances against credit limits

| Customer | Balance | Credit limit | Balance as share of limit |
| :--- | ---: | ---: | ---: |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | 40.8% |
| The Lantern Room | 6,484.91 | 7,000.00 | 92.6% |
| Westgate College Catering | 4,699.53 | 15,000.00 | 31.3% |
| Maple Court Care Home | 2,417.84 | 7,000.00 | 34.5% |
| Saltmarsh Inn | 2,157.01 | 10,000.00 | 21.6% |

## Accounts meeting the hold rule (policy 4.1)

| Customer | The 4.1 line it meets | The figure that triggers it |
| :--- | :--- | :--- |
| Harbourline Hotels Group | line 1: oldest open invoice INV-4141 is 72 days overdue (more than 60) | 72 days overdue |

Closest to each trigger without meeting it:

- Oldest open invoice under 60 days: INV-4161 (Harbourline Hotels Group), 58 days overdue — 2 days of runway before the account goes on hold.
- Highest balance as a share of its limit: The Lantern Room at 92.6% — the limit allows up to 110 percent before the account goes on hold.

## Invoices at the 45-day final-notice stage (policy 5.1)

| Invoice | Customer | Days overdue | Amount |
| :--- | :--- | ---: | ---: |
| INV-4161 | Harbourline Hotels Group | 58 | 1,115.12 |

Invoices over 60 days are not here: they are already past this stage, on the hold list above.

## Needs a person

- The 6 unallocated payments above: the Credit Controller contacts each customer within 5 working days (policy 8.2).
- Harbourline Hotels Group meets policy 4.1: the Credit Controller proposes the hold, the Finance Manager approves it (policy 4.3); an account over 10,000 limit means the Owner is told the same day.
- Each invoice on the 45-day list gets a final notice the Finance Manager signs (policy 5.1, 11).

*Draft, not sent: a person reads and signs every customer message (policy 5.3).*
