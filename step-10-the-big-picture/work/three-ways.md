# Step 10: One job, three ways

The job: "find the payments that need a person" in Copperleaf's week 44 payments. Done three
ways, in this thread. The rungs are the Preface's ladder of interaction
(preface, "The ladder of interaction"), quoted for each row.

| What I typed | What came back | Which rung of the ladder of interaction | What my job became |
| :--- | :--- | :--- | :--- |
| **As a chatbot question,** in an ordinary chat with no files: "What should a finance team do with a customer payment that has no invoice reference?" | A general answer about unallocated payments: record it, don't apply it by guesswork, contact the customer. No Copperleaf files, no list — just something to read, judge and act on. | **Query** — "Search era: the unit is a query, and you read, judge and act." | **Asking.** I asked, read the answer and used my own judgement; nothing was checked against the files because none were there. |
| **As a delegated task,** in the project thread: "Using copperleaf/payments-week-44.csv, copperleaf/invoices.csv and section 8 of the policy, list last week's payments that need a person, with the reason for each. Save nothing; just show me." | A concrete list: eight payments that need a person, each with its section-8 reason — PAY-9035 part payment, PAY-9036 overpayment, PAY-9037 unreferenced, PAY-9038 combined, PAY-9039 and PAY-9040 duplicates of already-paid invoices, PAY-9041 unknown payer, PAY-9042 no such invoice — totalling 5,583.37, while the other 34 match one open invoice exactly. | **Task** — "Agent era: the unit is a task, and you check each task." | **Checking.** I checked every row of the list against the two files and section 8 before I could trust it; the work was done, my job was verifying it. |
| **As a standing responsibility** (described, not set up): "Describe, in under 200 words, how 'find the payments that need a person' would work as a standing responsibility of an AI worker at Copperleaf: what would start it each week, what it would read, what it may and may not do, who checks it and who it answers to." | The job described as a role: started by the week's payments file landing (a scheduled task, not a request), reading the payments, invoices, policy v4.0 and the corrections file; matching exact payments and drafting a "needs a person" list; never applying by guesswork, never writing corrections, never sending (5.3); checked by Ben under 8.2, answering to Rosa under 8.3 and 10.4. | **Role** — "AI Worker era: the unit is a role, and you define intent and verify outcomes." | **Setting limits and reviewing.** Nobody asks it each week; instead I define what it may and may not do, and I review its output. The one-off question became a standing responsibility with named limits and a named checker. |

The pattern up the ladder: each rung does more of the work on its own, and each asks more of
me — I stop asking (query), start checking (task), and end up setting the limits and reviewing
the outcome (role).

**Before you commit this:** correct any cell that isn't what actually happened, especially the
first row — the ordinary-chat answer isn't in this thread, so "What came back" there describes
the shape of the answer, not your specific one.
