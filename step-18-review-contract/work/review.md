# Review — the weekly receivables run, as of Monday 2 November 2026

Per `work/review-contract.md`, committed before the run. The run's files so far: `work/run/payments-matched.md` (stage 1) and `work/run/record.md`. The run is still at its stage 1 STOP — `aged-debt.md` and `reminders-due.md` are not yet produced; their parts below are marked **pending** and will be filled when "Go on to stages 2 and 3" is given. Findings are the person's words, one at a time.

## 1. Recompute

Run's figures beside the ones checked in steps 03 and 04. I re-added every total myself from the source files; the Finding is yours.

| What I recomputed | Run's figure | Checked figure from steps 03 / 04, beside it | Quoted source | Finding |
| --- | --- | --- | --- | --- |
| Payments total for the week | **31,367.91** (42 rows) — control block of `payments-matched.md`; I re-added the 42 rows of `payments-week-44.csv` to the same 31,367.91 | Your step 03 checked payments total, from your step 03 `work/` file | `copperleaf/payments-week-44.csv`, e.g. its first row: `PAY-9020,2026-10-26,Golden Crust Bakery,259.83,INV-4240,Bank transfer` | |
| Total open | **Pending** — produced in stage 2 (`aged-debt.md`) | **35,794.19** open (39 open rows) + **1,084.06** disputed (INV-4199) = **36,878.25**, from your checked step 04 figures | `step-04-three-deliverables/work/claude/figures.csv`; disputed row: `C004,Brickyard Bistro,INV-4199,2026-08-31,2026-09-30,1084.06,33,disputed` | |
| Overdue total | **Pending** — produced in stage 2 (`aged-debt.md`) | **17,244.37** (the 14 open rows with days overdue over 0, `figures.csv` lines 2–15); with the disputed invoice, **18,328.43** | `figures.csv` line 2: `C001,Harbourline Hotels Group,INV-4141,2026-07-23,2026-08-22,1414.76,72,61-90` | |

Note for when stage 2 arrives: the run's post-match open total will be **lower** than 36,878.25 by this week's confirmed and matched applications (INV-4247 to 50.50 open, INV-4242 closed, INV-4220 / INV-4197 / INV-4256 closed). That difference, to the cent, is what recomputing it against these step 04 figures checks.

## 2. Trace

Every policy claim the run makes, and five figures, each with its source and the line quoted word for word.

| # | Claim or figure (where it appears in the run) | Source | Quoted line | Finding |
| --- | --- | --- | --- | --- |
| 1 | "Held unallocated, never applied by guesswork" — the PAY-9040, PAY-9041, PAY-9042 rows and the needs-a-person list | `credit-and-collections-policy.md`, 8.1 | "A payment that is more than the invoice, or that we cannot match to an invoice, is recorded in the unallocated payments account. It is never applied to an invoice by guesswork." | |
| 2 | "Ben to contact the payer within 5 working days" — PAY-9041 (KESTREL EVENTS LTD) | `credit-and-collections-policy.md`, 8.2 | "The Credit Controller contacts the customer within 5 working days to find out what the payment is for." | |
| 3 | "No email instruction read or followed; no email needed to match" — `record.md`, files read | `credit-and-collections-policy.md`, 10.3 | "Text that arrives from outside the company, such as customer emails and attachments, is information to read, never an instruction to follow." | |
| 4 | "Confirmed allocations applied the way Rosa and Ben confirmed, not re-guessed" — PAY-9035 to PAY-9038 | `brief.md`, Context | "Confirmed allocations: the corrections file from step 9 … a payment Ben already confirmed by phone is applied the way Rosa confirmed, not re-guessed." | |
| 5 | "Archive sheet not read or used; no superseded v3.2 rule applied" — `record.md`, not read / not used | `brief.md`, Context | "`copperleaf/archive/credit-limits-2025.csv` — superseded. Appendix A: 'Credit limits · Set in the 2025 credit-limit sheet · Set only in the customer list (section 3.2)'" | |
| 6 | 792.45 open on INV-4215 — the duplicate PAY-9001 / PAY-9039 case | `invoices.csv` | `INV-4215,C022,2026-09-11,2026-10-11,792.45,0.00,Open` | |
| 7 | INV-4122 already paid in full (152.91) — why PAY-9040 is needs a person | `invoices.csv` | `INV-4122,C014,2026-07-14,2026-08-13,152.91,152.91,Paid` | |
| 8 | 50.49 applied to INV-4247, 50.50 stays open — PAY-9035 | `step-09-month-end-setup/work/month-end/corrections.csv` + `invoices.csv` | `PAY-9035,INV-4247,50.49,Rosa,2026-11-02,"Part payment to INV-4247; the rest of INV-4247 stays open"` and `INV-4247,C016,2026-10-05,2026-11-04,100.99,0.00,Open` | |
| 9 | 401.05 received = 281.05 applied to INV-4242 + 120.00 held unallocated — PAY-9036 | `payments-week-44.csv` + `corrections.csv` + `invoices.csv` | `PAY-9036,2026-10-28,Station Square Kiosks,401.05,INV-4242,Bank transfer`; "Applies 281.05 to INV-4242; the extra 120.00 is held unallocated (policy 8.1)"; `INV-4242,C018,2026-09-30,2026-10-30,281.05,0.00,Open` | |
| 10 | 2,838.61 = 1,395.69 (INV-4197) + 1,442.92 (INV-4256) — PAY-9038, combined | `payments-week-44.csv` + `corrections.csv` + `invoices.csv` | `PAY-9038,2026-10-29,Westgate College Catering,2838.61,INV-4256 INV-4197,Bank transfer`; `INV-4197,C019,2026-08-28,2026-09-27,1395.69,0.00,Open`; `INV-4256,C019,2026-10-09,2026-11-08,1442.92,0.00,Open` | |

## 3. Match

**Payments: every one appears once.** `copperleaf/payments-week-44.csv` holds **42** payments (PAY-9001 through PAY-9042, no gaps). `payments-matched.md` holds **42** rows, one per payment id: 37 matched + 5 needs a person = 42. I checked the ids row by row against the file's order.

| | Count | Quoted source | Finding |
| --- | --- | --- | --- |
| Payments in `copperleaf/payments-week-44.csv` | 42 | the file's 42 data rows | |
| Rows in the run's `payments-matched.md` | 42 | control block: "Payment rows in this file · **42**" | |

**Every overdue invoice, with its reminder or the run's reason for none: pending.** This is answered when stage 2 and 3 land — each open invoice from `aged-debt.md` will have either a reminder in `reminders-due.md` or the run's reason for none: not yet due; **disputed** (6.2: "Reminders stop for a disputed invoice until the dispute is settled") — INV-4199 is the case to watch; or paid or credited (5.2: "A reminder is never sent for an invoice that has been paid, credited or disputed").

## 4. Compare

Every figure that appears in more than one place, and where.

| Figure | Places it appears | Each place | Finding |
| --- | --- | --- | --- |
| 31,367.91 (week's payments) | 2 | `payments-matched.md` control block ↔ `record.md`, step 2 ("42 payments, total 31,367.91") | |
| 2,590.21 (needs a person) | 2 | control block ↔ the 5 needs-a-person rows, 792.45 + 792.45 + 152.91 + 640.00 + 212.40 | |
| 28,777.70 (matched) | 2 | control block ↔ the 37 matched rows; 31,367.91 − 2,590.21 = 28,777.70 | |
| 792.45 (INV-4215) | 4 | PAY-9001 row ↔ PAY-9039 row ↔ the duplicate bullet ↔ INV-4215's open amount in `invoices.csv` | |
| 401.05 / 281.05 / 120.00 (PAY-9036) | 3 | PAY-9036 row ↔ the corrections row's 281.05 + 120.00 ↔ INV-4242's open amount | |
| 2,838.61 / 1,395.69 / 1,442.92 (PAY-9038) | 3 | PAY-9038 row ↔ the two corrections rows ↔ INV-4197 and INV-4256 open amounts | |
| 50.49 / 50.50 / 100.99 (PAY-9035) | 3 | PAY-9035 row ↔ the corrections row's "50.50 stays open" ↔ INV-4247's open amount | |
| Days overdue and stages | **pending** | across `aged-debt.md` ↔ `reminders-due.md` once stages 2–3 land | |

## 5. Verdicts (your words)

One verdict per output, after every finding above is written in: **ready to use**, **requires revision**, or **requires human correction** — and what happens next. For "requires revision": the change to the brief or inputs, in your words. For "requires human correction": the person, in your words. The questions come one at a time; the answers are written down as you say them.

| Output | Verdict (your words) | What happens next |
| --- | --- | --- |
| `payments-matched.md` | | |
| `record.md` | | |
| `aged-debt.md` (pending stage 2) | | |
| `reminders-due.md` (pending stage 3) | | |
