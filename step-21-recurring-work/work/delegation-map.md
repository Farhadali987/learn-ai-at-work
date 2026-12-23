# Delegation map — Copperleaf weekly receivables work

From payments arriving to reminders going out. Each step: who does it, the three gates from 9.1 (may it go to a worker; who should own it; what supports it), and the policy section that applies. "Worker" = the Copperleaf Receivables Worker; people are named. Sending, approving holds, refunds and anything about bank details stay with people.

| # | Step | Who does it | Gate 1: may it go to a worker? | Gate 2: who should own it | Gate 3: what supports it | Policy section |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Payments arrive (bank file downloaded) | Ben (Credit Controller) | No — the file is the source of truth; the worker reads it, it doesn't fetch it | Ben | The bank's remittance file for the week | 8.1 |
| 2 | Match each payment to an open invoice; flag over, partial, combined, unreferenced | **Worker** | Yes — routine, repeatable, low-stakes internal work; a person checks before use (10.4) | Worker runs it; Rosa owns the result | `payments-week-NN.csv`, `invoices.csv`, `customers.csv`, the step 9 corrections file | 8.1, 1.2 |
| 3 | Age every open invoice and mark its 5.1 stage | **Worker** | Yes — routine calculation from the ledger; a person checks before use | Worker runs it; Rosa owns the result | `invoices.csv`, `figures.csv`, policy v4.0 §5.1 | 5.1, 10.4 |
| 4 | Watch credit limits and balances daily; propose holds where 4.1 is met | **Worker** (propose only) | Yes — the watch is routine; the *decision* to hold is not | Worker proposes; Rosa approves (4.3); Amira told same day if the limit is above 10,000 | `customers.csv` (limits, 3.2), `invoices.csv`, policy v4.0 §4.1 | 3.2, 4.1, 4.3 |
| 5 | Log a dispute within 2 working days, with invoice, reason and evidence | **Worker** (drafts the log) | Yes — drafting the record is routine; the evidence is the customer's (6.1) | Worker drafts; Ben gathers evidence; Rosa approves any credit note | `copperleaf/emails/`, `invoices.csv`, policy v4.0 §6.1–6.2 | 6.1, 6.2 |
| 6 | Draft the 7-day and 21-day reminders from the approved templates, checked against the ledger | **Worker** | Yes — drafting from templates is the worker's rung (draft) | Worker drafts; Ben reads and sends (5.3) | Approved templates, `invoices.csv`, `customers.csv`, policy v4.0 §5.2 | 5.2, 5.3 |
| 7 | Draft the 45-day final notice, signed by the Finance Manager | **Worker** (draft only) | Yes — drafting only; signing and sending are not delegated | Worker drafts; Rosa signs and sends (section 11) | Approved templates, `invoices.csv`, policy v4.0 §5.1 row 45 | 5.1, 11 |
| 8 | Send every customer message (reminders, final notices) | **Person — Ben, or Rosa** | No — 5.3: "A person reads and sends every customer message" | The person who sends it owns it | The draft in the worker's `work/` folder, plus the ledger check | 5.3, 11 |
| 9 | Place an account on hold | **Person — Rosa** (on the worker's proposal) | No — 4.3: the Credit Controller proposes, the Finance Manager approves | Rosa | The worker's proposal, the overdue invoice, the balance | 4.1, 4.3 |
| 10 | Lift a hold | **Person — Rosa** | No — 4.4: "Only the Finance Manager may lift a hold" | Rosa | Evidence that 4.1's cause is cleared, or a written payment plan (4.4) | 4.4 |
| 11 | Approve a credit note (up to 500 / up to 2,500 / above) | **Person — Ben or Rosa or Amira** | No — 6.3 and section 11 set the approval by amount | Ben (≤500), Rosa (≤2,500), Amira (>2,500) | Dispute log, evidence, invoice number | 6.1, 6.3, 11 |
| 12 | Approve a write-off | **Person — Rosa or Amira** | No — 7.2 and section 11 | Rosa (≤250), Amira (>250), after two documented attempts (7.1) | Collection history, evidence | 7.1, 7.2, 11 |
| 13 | Refund an overpayment | **Person — Rosa** (on the worker's proposal) | No — 8.3 and section 11 | Rosa | The unallocated queue, the payment record, the bank account on file | 8.1, 8.3, 11 |
| 14 | Change bank or contact details | **Person — Rosa** (after Ben's phone call) | No — 9.1–9.3: never by email alone | Ben checks by phone on the number on file; Rosa approves | The email, the number on file, a second person's approval | 9.1, 9.2, 9.3, 9.4 |
| 15 | Set or change a credit limit | **Person — Rosa or Amira** | No — 3.3 and section 11 | Rosa (up to 10,000), Amira (above 10,000), on the worker's proposal | `customers.csv`, the annual February review, the "late twice in three months" trigger (3.4) | 3.3, 3.4, 11 |
| 16 | Run the February limit review and the "late twice in three months" trigger | **Worker** (prepares the list) | Yes — preparing the list is routine; the changes are approved by people | Worker prepares; Rosa approves | `customers.csv`, `invoices.csv`, policy v4.0 §3.4 | 3.4, 3.3 |

## The three mapping errors from 9.1, checked against this map

1. **Delegating what should stay with a person.** I checked every outward or approving step (8, 9, 10, 11, 12, 13, 14, 15) and kept each with a named person; the worker's rung on those is *propose* or *draft* at most, never *execute*. The one place a reader might mistake it is step 1 (downloading the bank file): it is not the worker's job, because the worker has no source-of-truth for money that arrives. No error present.

2. **Not delegating what a worker could do.** I checked the routine, repeatable, low-stakes steps (2, 3, 4, 5, 6, 7, 16) and all of them go to the worker, at *execute (internal)* or *draft*. Nothing that a worker could do is left for a person to do by hand. No error present.

3. **Delegating without the right support.** Each worker step names what supports it (the files, the templates, the policy, the corrections file). The one gap I flagged: step 5 (dispute logging) depends on the customer's evidence (the signed returns note, the photo), which is not in any file the worker reads — Ben has to supply it. If the evidence is missing, the worker logs what it can and stops; it does not invent the amount. That is a support gap to close, not an error in the map.

## What the map leaves with people

- Sending, approving holds, refunds, write-offs, credit notes, credit limits, and anything about bank or contact details (9.1–9.4) — all with Rosa, Ben or Amira. The worker drafts or proposes; a person decides and acts.
- The 35-day phone call stays with Ben (section 5 table: "35 · Phone call to the customer's accounts contact · Credit Controller") — a person, not the worker.
- Final notices are drafted by the worker but signed and sent by Rosa (section 11).
- The worker never moves money, never changes a record, never sends a message (5.3, 1.2).
