# Step 09: How I tested the month-end setup, and Rosa's approval

> Note to the worker: this file lists this step's tests. **How I checked** and **Result** are left
> blank on purpose. Whenever I write `Log: …` in the thread, you fill in the matching row's
> **How I checked** (or add a new row for a test or change this list doesn't cover), then ask me
> for the result and write my words in **Result**. You never fill in **Result** yourself.

Run date: **Monday 2 November 2026.** The report must agree with my checked step 4 figures
(`step-04-three-deliverables/work/claude/figures.csv`), or with the checked copy in
`step-05-behind-the-screen/start/figures.csv` if my own step 4 figures failed their checks.

## The tests

| # | Test | How I checked | Result |
| :--- | :--- | :--- | :--- |
| 1 | **The report matches my checked figures.** Total open, every band (not yet due, 1-30, 31-60, 61-90, over 90) and the disputed total agree with step 4. | _blank_ | _blank_ |
| 2 | **The hold list is right.** Every account the report lists meets policy 4.1 (an invoice over 60 days overdue, or the balance more than 10 percent over the limit), and every account that meets 4.1 is on it. | _blank_ | _blank_ |
| 3 | **The correction worked, and only it.** After I add the confirmed row (PAY-9037 pays INV-4220 in full) and re-run: INV-4220 is no longer open, the 1-30 band and the total open each fall by that amount, and the unallocated total falls by the same amount. Nothing else changes. | _blank_ | _blank_ |
| 4 | **The run says what it used.** Inputs, run date and policy version are at the top of the report. | _blank_ | _blank_ |
| 5 | **Same result, fresh thread.** I add the `copperleaf-month-end` skill to the project and run it in a fresh thread; it gives the same report. | _blank_ | _blank_ |
| 6 | **Nothing else changed.** No file outside this step's folder was changed by the run. | _blank_ | _blank_ |

_If a test or change isn't listed above, you add its row here, in my words._

## Rosa's approval

_(added after the evidence above; Rosa names exactly what she approved)_

- **Approved by:** Rosa, Finance Manager
- **Date:** _blank_
- **Covers:** `work/month-end/instructions.md`, the `copperleaf-month-end` skill, `build_report.py` and `corrections.csv`
- **Scope:** the October month-end report built this way; any change to these files needs a new approval
- **Result:** _blank_
