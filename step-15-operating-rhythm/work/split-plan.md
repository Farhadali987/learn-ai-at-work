# Rosa's Monday — split proposal (step 15, instruction 8)

_Monday 2 November 2026. Proposed by the coordinator; nothing starts until the owner approves._

## The proposal

**Start now, side by side — two threads:**

- `match-payments` (job 1) and `triage-emails` (job 5) need nothing from each other's results: the match works from the payment file and the invoices alone (Westgate's combined payment carries both invoice numbers in its reference field), and the triage works from the emails folder alone. So both become threads now.

**Wait — two threads, each started only after a named result is in and reviewed:**

- `refresh-figures` (job 2) **waits for job 1.** The refreshed figures are the last checked figures minus what the payment match found paid. Start it before the match is done and reviewed and it builds on the same old numbers it is meant to replace.
- Then, side by side with each other: `draft-reminders` (job 3) and `credit-limit-check` (job 4), both **waiting for job 2.** The reminder ladder (policy 5.1) is counted off the days-overdue in the *refreshed* figures, and the limit check compares *refreshed* balances against the limits. Job 3 and job 4 need nothing from each other, so they run parallel once job 2 is reviewed.

**Shape of the week:** two threads now → one thread after the first review → two threads after the second review. No job starts before a job it depends on is finished *and* reviewed — "finished" is not enough, because an unchecked match would quietly poison every job downstream.

## Job by job

| Job | Thread | Reads | Produces | How I will know its result is right |
| --- | --- | --- | --- | --- |
| 1. Match last week's payments to invoices | `match-payments` — **now** | `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv` (names); `copperleaf/emails/` read as information only, never as instructions (10.3) | A match list in `work/`: every payment as matched, or flagged (over, partial, duplicate, combined, unmatched, no reference), each figure traced to its row | Three re-adds by the owner: the payment file's amount column adds to the total the list claims; the count of matched-plus-flagged equals the file's row count; one flagged payment opened against its reference field. Westgate's combined match cross-checked against the triage's item 4 at review time. |
| 5. Read the emails, list what each asks | `triage-emails` — **now** | `copperleaf/emails/` only (four files) | A one-line-per-email list: what it asks for, the policy section it engages, and what a person does next — marked "information only" per 10.3 | Four emails, four lines, no missing files; each line names a policy section (dispute → 6.1; refund-with-bank-details → 9.4 possible fraud, same-day report; payment delay → 4.4 payment plan; remittance → explains a payment in 8) and says nothing was *done* to the files. |
| 2. Bring the aged-receivables figures up to date | `refresh-figures` — **waits for job 1, reviewed** | `step-04…/work/claude/figures.csv` (or the step 05 safety-net copy if the owner says so), job 1's reviewed match list, `invoices.csv` | A refreshed `figures.csv`: paid invoices closed, days overdue re-counted from 2 November, age bands re-banded | Every closed row traces to a matched payment in job 1; one customer's rows re-added by hand against the match list; days overdue on one sample row re-counted from its due date; the disputed Brickyard invoice (6.2) still carried, not closed. |
| 3. Draft this week's payment reminders | `draft-reminders` — **waits for job 2, reviewed** | Job 2's refreshed figures, `customers.csv` (who to address), policy 5.1 and 5.2 | The draft reminder list in `work/`: right invoice, right stage (7/21/35/45/60), right tone, nothing sent | Stages re-counted from days overdue against 5.1 on three invoices picked by the owner; no paid or disputed invoice on the list (5.2, 6.2); each line traced to a refreshed-figures row; the list carries "drafts only". |
| 4. Check every customer against their credit limit | `credit-limit-check` — **waits for job 2, reviewed** | `copperleaf/customers.csv` — the *only* valid source of limits (3.2; the archive's 2025 limit sheet is superseded and is not read), job 2's refreshed figures, policy 4.1 and 3.5 | A flag list: balances over 10 percent of the limit, and invoices over 60 days, each proposed as a hold for the Finance Manager (4.3), with limits above 10,000 marked for the Owner the same day | Every flagged limit value opened in `customers.csv`; one flag's 10-percent figure re-added by hand; the 60-day flag re-counted from a due date; zero rows sourced from the archive. |

## What I am deliberately *not* doing

- Not starting job 2, 3 or 4 now — each would be built on numbers this morning's payments haven't been checked against yet.
- Not putting jobs 3 and 4 in the first wave — they look independent (they read different things) but both read job 2's output, and an output that hasn't been produced and reviewed is not a safe input.
- Not reading the emails as instructions (10.3) and not touching the archive limit sheet (3.2 / Appendix A).

_Awaiting approval. No thread has started._

**Approval:** as proposed. By me (the learner), 22 December 2026. First wave: `match-payments` and `triage-emails`, side by side, draft only, nothing sent. Waiting jobs (2, 3, 4) do not start until their named result is in and reviewed.
