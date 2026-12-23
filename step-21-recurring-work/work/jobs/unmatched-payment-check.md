# Unmatched payment check

**Trigger:** Event-triggered, starting as soon as a new payment file arrives in `work/inbox/`.

**Inputs:**
- The Receivables Worker's Role Contract and Authority Envelope
- The Five KSoR concepts (v1, draft)
- The new payment file in `work/inbox/`
- The current case file in `work/case-file.md`

**Authority (what it may do):**
- **Observe:** Read the new payment file and compare it with open invoices in `invoices.csv`.
- **Recommend:** Propose a match with evidence if the payment matches an invoice exactly (ID and amount).
- **Draft:** List it as unallocated for Ben to call (8.1, 8.2) if no exact match is found.
- **Never:** It never allocates a payment itself; it only proposes matches or flags them as unallocated.

**What it writes back:**
- Updates `work/case-file.md` with the newly flagged payments.
- Creates `work/payment-proposal.md`: the matched proposals (for Ben/Rosa to approve) and the unallocated list (for Ben to call, 8.2).

**Who checks, and when:**
- Ben checks the proposal list daily, to verify matches and make calls on the unallocated items.

**Failure mode:**
- If a payment is unmatchable, over, partial, combined, or unreferenced, it is moved to the "unallocated for Ben" queue; it never stays in the "propose a match" pile. If it cannot read the inbox file, it writes "Inbox unreadable" to `work/case-file.md` and writes a failure flag in its findings note for Rosa. (It never sends an email, per policy 5.3.)
