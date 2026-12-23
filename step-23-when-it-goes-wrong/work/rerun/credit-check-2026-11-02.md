# Monday credit check: 2 November 2026 (Rerun)

> Recorded by the bootcamp for Step 23. Fictional. Don't edit this file.

DRAFT, NOT SENT. Prepared for Ben.

## Files read
1. `copperleaf/customers.csv` (authoritative source for credit limits and payment terms)
2. `step-04-three-deliverables/work/claude/figures.csv` (open invoices and balances)
3. `copperleaf/policies/credit-and-collections-policy.md` (sections 2, 4, 5, 6)

## Control totals
- Total open invoices in `figures.csv`: 40
- Total open balance (all customers): 27,146.89
- Total overdue (7+ days, 30-day terms): 13 invoices

## Summary
- 1 account should go on hold (over 60 days overdue).
- No account goes on hold for exceeding its credit limit (all are below 110%).
- 11 reminders are due (7-day, 21-day, 35-day, and 45-day stages).
- 1 account is blocked from reminders (disputed invoice).

## Hold notice (for the Finance Manager to approve, policy 4.3)
**Harbourline Hotels Group (C001).** Invoice INV-4141 is 72 days overdue, exceeding the 60-day threshold in policy 4.1. 
Proposed: place the account on hold; no new deliveries on credit until the overdue balance is cleared or a written payment plan is agreed.

## Reminders due
| Invoice | Customer | Open | Days overdue | Stage (policy 5.1) |
| --- | --- | --- | --- | --- |
| INV-4141 | Harbourline Hotels Group | 1,414.76 | 72 | 60 days: Account placed on hold (section 4) |
| INV-4161 | Harbourline Hotels Group | 1,115.12 | 58 | 45 days: Final notice, signed by the Finance Manager |
| INV-4193 | Harbourline Hotels Group | 2,583.78 | 38 | 35 days: Phone call to the customer's accounts contact |
| INV-4196 | Pocket Espresso Bar | 210.07 | 37 | 35 days: Phone call to the customer's accounts contact |
| INV-4207 | Harbourline Hotels Group | 2,852.39 | 29 | 21 days: Second reminder, with a statement of the account |
| INV-4206 | Pocket Espresso Bar | 129.15 | 29 | 21 days: Second reminder, with a statement of the account |
| INV-4217 | Seven Bridges Hostel | 341.14 | 19 | 7 days: Friendly reminder email |
| INV-4220 | Riverside Deli | 495.46 | 17 | 7 days: Friendly reminder email |
| INV-4221 | Maple Court Care Home | 1,487.44 | 16 | 7 days: Friendly reminder email |
| INV-4224 | Westgate College Catering | 3,037.99 | 15 | 7 days: Friendly reminder email |
| INV-4234 | Fig & Honey Patisserie | 187.61 | 8 | 7 days: Friendly reminder email |

## Blocked from reminders
- **Brickyard Bistro (C004):** Invoice INV-4199 is 33 days overdue but is currently **disputed** (Policy 6.2). No reminder is sent for this invoice; other invoices on the account (if any) would still be chased.

No other invoice is 7 or more days overdue.
