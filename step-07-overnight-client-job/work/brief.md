# Brief: overnight statement pack for Copperleaf's overdue customers

Working date: Monday 2 November 2026. Everything in this pack is a draft: Rosa, the
Finance Manager, checks and signs it in the morning. Nothing in the pack is sent.

## Outcome

For every Copperleaf customer with an invoice past its due date on 2 November 2026:

- a statement of the account: all of the customer's open invoices and its total open balance, and
- where the credit policy's reminder schedule (section 5.1) calls for one, a draft reminder at the
  highest stage the customer's overdue invoices have reached.

A customer whose overdue invoices are all under 7 days past due gets a statement only: the schedule
starts at 7 days, so no reminder is due.

## Where each fact comes from

- Open invoices, amounts, due dates, days overdue and age bands:
  `step-04-three-deliverables/work/claude/figures.csv` — the checked 2 November 2026 figures.
  Use it as the source of the numbers; do not recompute it.
- Customer names: `copperleaf/customers.csv`.
- The reminder schedule, who does each stage, and the dispute rules:
  `copperleaf/policies/credit-and-collections-policy.md`, version 4.0. Name the stage and the
  section every reminder follows:

  | Stage (days after the due date) | Action (policy 5.1) | Who |
  | :--- | :--- | :--- |
  | 7 | Friendly reminder | Credit Controller |
  | 21 | Second reminder, with a statement of the account | Credit Controller |
  | 35 | Phone call to the customer's accounts contact | Credit Controller |
  | 45 | Final notice, signed by the Finance Manager (5.1, 11) | Finance Manager |
  | 60 | Account placed on hold: proposed by the Credit Controller, approved by the Finance Manager (4.3) | Finance Manager |

- A customer's reminder is at the highest stage any of its overdue invoices has reached. No
  reminder for an invoice under 7 days past due.
- Disputed lines (`age_band` "disputed" in figures.csv) never get a reminder (6.2). Where the
  customer that a disputed line belongs to is in the pack, the line appears on that customer's
  statement marked "in dispute". The disputed amount is shown on its own in the index control
  totals, never inside the chased total.
- A customer is in the pack when it has at least one non-disputed invoice past its due date in
  figures.csv.

## What each customer file holds

One file per customer, named `<customer_id>-<short-name>.md` (for example `C001-harbourline.md`):

1. Header: the customer's name from customers.csv, the working date, and the mark **DRAFT, NOT
   SENT**. Address the statement to the customer's accounts team.
2. The statement: a table of all the customer's open invoices from figures.csv — invoice number,
   invoice date, due date, amount open, days overdue, age band, with any disputed line marked
   "in dispute" — then the total open balance, the total past due, and the disputed amount on its
   own line where it applies.
3. The reminder draft, below the statement and marked **DRAFT, NOT SENT**: the stage reached, the
   policy section it follows, who carries it out or signs it, and the invoice that drives it (the
   customer's oldest overdue invoice at that stage). Omit this section when no reminder is due.

`index.md` in the same folder:

- Control totals first: how many customers are in the pack, how many overdue invoices they carry,
  the total past due between them, and the disputed amount shown on its own.
- Then a table of every customer in the pack: the customer, its customer id, the file name, its
  balance past due, and each overdue invoice's stage ("none — under 7 days" where the schedule
  has not started).
- A "Needs a person" section at the bottom: anything in this job that did not fit the policy,
  listed as found, not guessed.

## Constraints

- Draft only: send nothing, contact nobody. No tool sends a reminder (5.3); a person reads and
  sends every customer message.
- Use only the three files named above. No other files, no web, no connectors.
- Leave out contact names (10.2): no contact names in any statement, and no bank details
  anywhere.
- Do not invent: figures.csv holds open invoices, not payment or credit history, so the
  statements cannot show them.
- If something does not fit the policy, write it in index.md under "Needs a person" instead of
  guessing.
- Change no file outside `step-07-overnight-client-job/work/statement-pack/`.
