# Monday Report — Aged debt and unallocated queue

**Trigger:** Scheduled task, every Monday at 7:00 AM (cloud project).

**Inputs:**
- The Receivables Worker's Role Contract and Authority Envelope
- The Five KSoR concepts (v1, draft)
- `copperleaf/customers.csv`, `copperleaf/invoices.csv`, and the current state in `work/case-file.md`
- The confirmed payment applications in `step-09-month-end-setup/work/month-end/corrections.csv`

**Authority (what it may do):**
- **Observe:** Read the invoice ledger and the customer list.
- **Execute (internal):** Age the open invoices and mark their 5.1 stage; identify invoices over 60 days overdue or 10 percent over limit for a hold proposal.
- **Draft:** Draft the weekly findings note summarizing the aged debt and the unallocated queue.
- **Escalate:** Propose holds to Rosa (4.3); flag any rule it cannot find or pattern that does not fit to a "needs a decision" note for Rosa or Ben.

**What it writes back:**
- Updates `work/case-file.md` with the new aging status of all open invoices.
- Creates `work/monday-report.md`: the aged-debt list, the current unallocated-payments queue, and any hold proposals.

**Who checks, and when:**
- Ben or Rosa checks the findings note and hold proposals each Monday morning, before Ben's call queue starts.

**Failure mode:**
- If the ledger or customer file cannot be read, the worker writes a "needs a person" flag to `work/case-file.md` and halts, alerting Rosa with a "System error: could not read ledger" note. It never guesses aging or status.
