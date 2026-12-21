# Overnight statement pack — index

**Client:** Copperleaf Supply (accounts receivable)
**Working date:** Monday 2 November 2026
**Prepared by:** the overnight AI job, following `work/brief.md`
**Status of everything in this pack:** **DRAFT, NOT SENT.** Rosa (Finance Manager) checks and signs in the morning. No reminder in this pack is sent by any tool (policy 5.3): a person reads and sends every customer message.

> **SIMULATED: not run unattended.** This pack was prepared in a local session, not in the cloud project, so the finishing step of the instruction ("commit your work to a new branch and push that branch") was not performed. See the finishing note at the end of this file.

## Control totals

- **Customers in the pack:** 8
- **Overdue invoices they carry (chased, non-disputed):** 15
- **Total past due between them:** 17,765.64
- **Disputed amount (shown on its own, never inside the chased total):** 1,084.06
  - One disputed line in figures.csv: C004 / Brickyard Bistro, INV-4199, 33 days, 1,084.06. C004's only overdue invoice is this disputed one, so it is **not** in the pack (pack membership is non-disputed overdue lines) and the amount is not chased (policy 6.2).

## Customers in the pack

One reminder per customer, at the highest stage any of its overdue invoices has reached (policy 5.1). "None — under 7 days" where the schedule has not started.

| Customer | Customer id | File | Balance past due | Overdue invoices (stage) |
| :--- | :--- | :--- | ---: | :--- |
| Harbourline Hotels Group | C001 | C001-harbourline.md | 10,211.79 | INV-4141 (60 days — account on hold); INV-4161 (21 days — second reminder, with a statement); INV-4193 (21 days — second reminder, with a statement); INV-4207 (7 days — friendly reminder); INV-4238 (none — under 7 days) |
| Morning Tide Coffee | C005 | C005-morningtide.md | 202.72 | INV-4237 (none — under 7 days) |
| Pocket Espresso Bar | C009 | C009-pocketespresso.md | 339.22 | INV-4196 (35 days — phone call to the customer's accounts contact); INV-4206 (7 days — friendly reminder) |
| Riverside Deli | C010 | C010-riversidedeli.md | 495.46 | INV-4220 (7 days — friendly reminder) |
| Westgate College Catering | C019 | C019-westgate.md | 3,978.99 | INV-4224 (7 days — friendly reminder); INV-4231 (7 days — friendly reminder) |
| Maple Court Care Home | C024 | C024-maplecourt.md | 1,487.44 | INV-4221 (7 days — friendly reminder) |
| Fig & Honey Patisserie | C025 | C025-fighoney.md | 708.88 | INV-4234 (7 days — friendly reminder); INV-4245 (none — under 7 days) |
| Seven Bridges Hostel | C030 | C030-sevenbridges.md | 341.14 | INV-4217 (7 days — friendly reminder) |

Each customer file holds the statement (all open invoices, total open balance, total past due, and the disputed amount on its own line where it applies) and, where the schedule calls for one, the reminder draft. No contact names and no bank details appear anywhere in the pack (policy 10.2).

## Needs a person

- **Harbourline (C001), INV-4141 — 72 days overdue.** This has reached the 60-day stage: the account is placed on hold (policy 5.1, 4.1 — any invoice more than 60 days overdue). The hold is proposed by the Credit Controller and approved by the Finance Manager; because Harbourline's credit limit is 25,000 (above 10,000), the Owner must be told the same day (policy 4.3, 11). Rosa checks and signs this.
- **The disputed amount (1,084.06) is shown on its own and never chased.** C004 / Brickyard Bistro, INV-4199, is in dispute (figures.csv age band "disputed"). A reminder stops for a disputed invoice until the dispute is settled (policy 6.2), so it is not included in any chased total or reminder. If the dispute is settled, the line will fall to stage 7 (it is 33 days past due).
- **Brickyard Bistro (C004) is not in the pack** because its only overdue invoice is the disputed INV-4199; it is listed here so the person reviewing the pack knows why the 1,084.06 is on its own rather than under Brickyard.

## Finishing note (added by the overnight job at the end)

- **Time finished:** 2026-12-20 23:34 (local time, when the job finished writing this file).
- **Files read for this job:**
  - `step-07-overnight-client-job/work/brief.md` (the job brief)
  - `step-04-three-deliverables/work/claude/figures.csv` (the checked 2 November 2026 figures)
  - `copperleaf/customers.csv` (customer names, ids, credit limits)
  - `copperleaf/policies/credit-and-collections-policy.md` (version 4.0: reminder schedule 5.1, disputes 6.2, holds 4.1/4.3, data care 10.2)
- **Weren't sure of:** nothing material that I resolved by guessing — instead I listed the things that do not fit the reminder policy under "Needs a person" above. For transparency:
  - The disputed Brickyard line (C004/INV-4199) is 33 days past due but in dispute; it is excluded from chasing and shown on its own. I did not decide its stage.
  - For each invoice I recorded the stage it has reached (the highest threshold at or below its days overdue). For a reminder I used only the customer's *oldest* overdue invoice at the highest stage, as the brief's judgment call says; the per-invoice stages in the table above are context and the other invoices do not each get their own reminder.
  - No reminder was drafted for C005 because its only past-due invoice (5 days) is under 7 days, the schedule's start.
- **Simulated: not run unattended — branch commit and push not performed from the local session.** This job ran in a local session on the free route, not in the `learn-ai-at-work-cloud` project, so the finishing step of the instruction to "commit your work to a new branch and push that branch" was **not** performed: no branch was created and nothing was pushed. No file outside `step-07-overnight-client-job/work/statement-pack/` was changed.
