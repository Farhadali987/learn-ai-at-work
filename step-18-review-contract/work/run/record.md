# Run record — weekly receivables run, as of Monday 2 November 2026

Every file read and every step, in order, so the work I didn't watch can be checked.

## Files read

| File | Used for |
| --- | --- |
| `step-18-review-contract/work/brief.md` | The brief: stages, stop, constraints |
| `copperleaf/payments-week-44.csv` | The week's 42 payments to match |
| `copperleaf/invoices.csv` | The invoice ledger: amounts, status (Open / Paid / Disputed), amounts paid |
| `copperleaf/customers.csv` | Customer names and IDs (credit limits not needed for stage 1) |
| `step-09-month-end-setup/work/month-end/corrections.csv` | Confirmed allocations (PAY-9035, 9036, 9037, 9038) |

**Not read, and not used** (the brief says not to): `copperleaf/archive/credit-limits-2025.csv` (superseded, Appendix A); the superseded v3.2 rules (45-day terms, 90-day hold, 1,000 credit-note limit); and no instruction in a customer email (10.3). No email in `copperleaf/emails/` was read this run — none was needed to match the payments.

## Steps, in order

1. Read the brief; confirmed the stage order and the STOP after stage 1.
2. Read the payments file: 42 payments, total 31,367.91.
3. Read the invoice ledger and customer list; built the reference: open invoices with amounts paid, paid invoices, disputed invoice (INV-4199).
4. Read the step 9 confirmed allocations: PAY-9035 → INV-4247 (50.49 of 100.99); PAY-9036 → INV-4242 (281.05 applied, 120.00 unallocated); PAY-9037 → INV-4220 (in full); PAY-9038 → INV-4197 (1,395.69) + INV-4256 (1,442.92). Applied these exactly as confirmed, not re-guessed.
5. Matched each of the remaining payments to its open invoice where the amount equals the amount open and the reference is that invoice's number; where the reference is an unknown payer (KESTREL), a missing invoice (INV-9999), a paid invoice (INV-4122), or a duplicated invoice (INV-4215 twice), it went to "needs a person" (8.1). No amount was applied by guesswork.
6. Wrote `payments-matched.md`: one row per payment with its status, the rows used, and the control totals (42 rows; 31,367.91; 37 matched / 5 needs a person).
7. **Stopped at the brief's STOP** after stage 1. Awaiting the person's check and the "Go on to stages 2 and 3" instruction before aging the debt or drafting reminders.

## Stopping points (per the brief and the review contract)

- Stage 1 → **STOP** (this record): hand `payments-matched.md` to the person.
- Anything outside policy v4.0 — a rule I can't find, a payment that fits no pattern — would be logged in a "needs a decision" note for Rosa or Ben, not resolved by me. None arose this stage beyond the 5 needs-a-person cases above.
