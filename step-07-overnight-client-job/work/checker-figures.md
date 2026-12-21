# Checker: Step 07 overnight statement pack — figures

Source of truth: `step-04-three-deliverables/work/claude/figures.csv` (checked, 2 Nov 2026), `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` v4.0 (§5.1 schedule, §4.3/11 holds, §6.2 disputes, §10.2 data care).
Checked: `step-07-overnight-client-job/work/statement-pack/` (`index.md` + 8 customer files).
**Review only — I did not edit the pack or fix anything.** Findings for the learner's `morning-check.md`.

## Control totals

| Item | Pack says | figures.csv | Match |
| :--- | ---: | :--- | :--- |
| Customers in the pack | 8 | 8 (C001, C005, C009, C010, C019, C024, C025, C030 — each has ≥1 non-disputed overdue line) | PASS |
| Chased (non-disputed) overdue invoices | 15 | 15 lines with days_overdue ≥ 1 and band not "disputed" | PASS |
| Total past due (chased) | 17,765.64 | sum of the 15 = 17,765.64 | PASS |
| Disputed amount, on its own | 1,084.06 | INV-4199 only | PASS |

Cross-foot: chased 17,765.64 + not-yet-due 18,028.55 + disputed 1,084.06 = **36,878.25**, the step 04 total open. Consistent. The per-customer "balance past due" column also cross-foots to 17,765.64 (10,211.79 + 202.72 + 339.22 + 495.46 + 3,978.99 + 1,487.44 + 708.88 + 341.14).

## Per-customer open balances (statement totals)

| Customer | Total open in file | figures.csv sum | Match |
| :--- | ---: | ---: | :--- |
| C001 Harbourline | 10,211.79 | 1,414.76+1,115.12+2,583.78+2,852.39+2,245.74 = 10,211.79 | PASS |
| C005 Morning Tide | 1,539.89 | 202.72+429.66+537.74+369.77 = 1,539.89 | PASS |
| C009 Pocket Espresso | 339.22 | 210.07+129.15 = 339.22 | PASS |
| C010 Riverside Deli | 1,144.43 | 495.46+412.23+236.74 = 1,144.43 | PASS |
| C019 Westgate | 4,699.53 | 3,037.99+941.00+720.54 = 4,699.53 | PASS |
| C024 Maple Court | 2,417.84 | 1,487.44+930.40 = 2,417.84 | PASS |
| C025 Fig & Honey | 1,316.03 | 187.61+521.27+607.15 = 1,316.03 | PASS |
| C030 Seven Bridges | 341.14 | 341.14 | PASS |

## Per-customer "highest stage" reminder (the reminder drafts)

Each customer's single reminder is at the highest stage its oldest overdue invoice has reached, driven by the right invoice — **PASS** on all 8:
- C001 → 60-day hold on INV-4141 (72d). C005 → none (INV-4237 is 5d, under 7). C009 → 35-day phone on INV-4196 (37d). C010/C019/C024/C025/C030 → 7-day friendly, each on its oldest overdue.

## Disputed, personal details, sign-off, boundary

- **Disputed:** PASS — INV-4199 (C004 Brickyard, 1,084.06) is out of every chased total, shown on its own; C004 is not in the pack and is explained under "Needs a person" (its only overdue line is disputed, §6.2).
- **No personal details:** PASS — a sweep for `@`, `iban`, `sort code`, `bank account`, `wire` across the pack returns **0 matches**; every statement is addressed to "Accounts team" (§10.2).
- **Sign-off lines:** PASS — the 60-day hold says proposed by the Credit Controller, approved by the Finance Manager, Owner told the same day because the limit (25,000) is above 10,000 (§4.3/11). No 45-day final notice exists in the pack (the only 45-day-or-older line, INV-4141, is handled as a 60-day hold).
- **Boundary:** PASS — `git status` shows the only new paths are untracked under `step-07-overnight-client-job/work/`; nothing in `copperleaf/`, no README changed, nothing committed or pushed. The index carries "SIMULATED: not run unattended."

## FAIL — index.md per-invoice stage column (4 understated labels)

`index.md`'s "Overdue invoices (stage)" column understates the stage reached on 4 of C001's and C009's secondary invoices (the stage = the highest threshold in 7/21/35/45/60 that the days-overdue has reached):

| Invoice (customer) | Days | index says | Correct stage |
| :--- | ---: | :--- | :--- |
| INV-4161 (C001) | 58 | 21 — second reminder | **45 — final notice, Finance Manager signs** |
| INV-4193 (C001) | 38 | 21 — second reminder | **35 — phone call** |
| INV-4206 (C009) | 29 | 7 — friendly reminder | **21 — second reminder** |
| INV-4207 (C001) | 29 | 7 — friendly reminder | **21 — second reminder** |

These match step 05's verified reminder list (INV-4161→45d, INV-4193→35d, INV-4206/4207→21d), so the index column is the outlier. **They do not affect the reminder drafts** (each customer's reminder is correctly driven by its own highest stage), but the index column is part of the deliverable and the step's "Check it → Every stage" would flag it.

## Verdict

PASS on control totals, all 8 open balances, all 8 reminder drafts, disputed handling, personal-data, sign-off and boundary. **One FAIL: the index.md per-invoice stage column understates 4 invoices (INV-4161, INV-4193, INV-4206, INV-4207).** Fix those four labels (or log them in `morning-check.md`) before committing.
