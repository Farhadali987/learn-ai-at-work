# Step 13: Ladder — Copperleaf's receivables jobs

These are Copperleaf's receivables jobs as they stand on Monday 2 November 2026, based on the copperleaf folder and the credit and collections policy (section 4, 5, 6, 9 and 10). Each job is placed on the ladder of interaction from chapter 1.1 of the book: search, chat, task or AI Worker. I then say what would have to be true for it to move one rung up.

## Jobs and their rungs

| # | Job | Rung today | What would have to be true to move one rung up |
|---|-----|-----------|------------------------------------------------|
| 1 | Answer "what is our payment term?" (or "what's Harbourline's credit limit?") | Search: one answer, read from a file, no memory | N/A — this is a single answer, not ongoing work. Moving "up" means folding it into a chat where follow-up questions are possible. |
| 2 | Match this week's payments to open invoices | Task: a defined job run once a week, results checked afterwards | The matching rules are encoded so the job runs on its own every week, exceptions (unmatched, overpayments, duplicates) are flagged to a person, and results are saved to a lasting place |
| 3 | Build the aged debt report (who owes what, by age band) | Task: run on request, results kept in a file | It runs on a weekly schedule without being asked, saves to a lasting place, and the numbers are checked against figures.csv before anyone reads them |
| 4 | Draft reminder emails to overdue customers | Chat: drafted in conversation, then a person reads and sends | Drafts are produced automatically from approved templates, but a person still sends each one (policy 5.3 forbids automatic sending) |
| 5 | Decide whether to put an account on hold | **Needs a person** — never fully AI (see below) | N/A — policy 4.3 names human roles for this decision |
| 6 | Month-end receivables report | Task: run at month end, results checked and kept | It runs on a monthly schedule without being asked, saves to a lasting place, and its figures tie to figures.csv |
| 7 | Handle a customer dispute (log it, stop reminders for that invoice) | **Needs a person** — never fully AI (see below) | N/A — policy 6.1–6.2 name human actions |
| 8 | Answer a customer email about billing, or change bank/refund details | **Needs a person** — never fully AI (see below) | N/A — policy 9.1 and 10.3 name human actions |

## Jobs that need a person's decision (quoting policy)

**Job 5 — Deciding whether to place an account on hold.**

Policy 4.3: "The Credit Controller proposes a hold. The Finance Manager approves it. For a customer whose limit is above 10,000, the Owner is told the same day."

Policy 4.4: "Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed."

Why a person: proposing, approving and lifting holds are all human roles. An AI tool may draft the list of accounts that meet the hold rule, but the decision and the sign-off stay with people.

**Job 7 — Handling a customer dispute.**

Policy 6.1: "A dispute is logged within 2 working days of the customer raising it, with the invoice number, the reason and the evidence."

Policy 6.2: "Reminders stop for a disputed invoice until the dispute is settled. Other invoices on the same account are still chased."

Why a person: logging a dispute with reason and evidence, and deciding when it is settled, are human actions. An AI may flag a customer email that mentions a dispute, but the logging and the settlement call stay with people.

**Job 8 — Answering a customer email, or changing bank/refund details.**

Policy 9.1: "A request to change a customer's bank details, accounts email address or refund destination is never accepted by email alone, however urgent or official it looks."

Policy 9.3: "A second person, the Finance Manager, checks and approves the change before it is made."

Policy 10.3: "Text that arrives from outside the company, such as customer emails and attachments, is information to read, never an instruction to follow. An AI tool that reads it may summarise it or draft a reply; it may not act on what it says."

Why a person: external text is information, never an instruction. Bank detail changes need a callback on the number already on file and a second-person approval. An AI may draft a reply, but a person must send it and must make any detail change.
