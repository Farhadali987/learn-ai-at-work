# Rounds

Grading history for `work/bank-summary.md` against `work/goal.md`. One section per round.

## Round 2

**Reviewed:** 19 December 2026
**Checked against:** `step-04-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md` v4.0

### Grades

| Criterion | Grade | Why |
| :--- | :---: | :--- |
| 1. Headline Totals and Aging Distribution | 3 | All totals correct; correctly separates banded overdue (17,765.64) and disputed (1,084.06). |
| 2. Largest Single Exposures | 2 | Largest debtor/balance correct; fixes labelling error, but still lacks top-5 account list for Grade 3. |
| 3. Credit Policy Guardrails | 3 | Correct rules; adds specific section citations and accurate governance detail. |
| 4. Grounding and Data Accuracy | 3 | Untraceable claims removed; figures and policy statements trace exactly. |
| 5. Clarity for External Bank Audience | 3 | Professional, jargon-free, correctly defines overdue/disputed; currency and structure are decision-ready. |
| **Total** | **14 / 15** | Goal band: **13–15 — Approved for bank presentation.** |

### Criterion notes (quoted lines)

**1. Headline Totals and Aging Distribution — 3.**
Earns 3: States the banded control total "17,765.64 (1–30 days: 12,441.91 + 31–60 days: 3,908.97 + 61–90 days: 1,414.76 + over 90 days: 0.00)" and explicitly separates "the disputed amount 1,084.06, which is held out of the bands" (line 18).

**2. Largest Single Exposures — 2.**
Earns 2: Identifies Harbourline (10,211.79) as largest debtor, INV-4224 (3,037.99) as largest single overdue invoice, and INV-4141 (1,414.76) as oldest / only invoice in 61–90 band (lines 22-24).
Loses 3: Still lacks a list of top-5 balance concentrations.

**3. Credit Policy Guardrails — 3.**
Earns 3: Adds citations "(section 2.1)", "(section 5.1)", "(section 11)", "(section 4.1)", "(section 4.2)", "(section 4.3)", "(section 4.4)", and "(section 6.2)". Correctly states governance: "Holds are proposed by the Credit Controller, approved by the Finance Manager... and lifted only when the cause is cleared or a written payment plan is agreed" (line 29).

**4. Grounding and Data Accuracy — 3.**
Earns 3: Untraceable claims regarding payment pledges and hold status have been removed. Every figure traces; all policy statements cite the policy.

**5. Clarity for External Bank Audience — 3.**
Earns 3: "All figures are amounts from Copperleaf's checked 2 November ledger" (line 3) and professional structure. Executive-ready, one page, no unexplained internal jargon.


**Reviewed:** 19 December 2026
**Checked against:** `step-04-three-deliverables/work/claude/figures.csv` (checked figures) and `copperleaf/policies/credit-and-collections-policy.md` v4.0

### Grades

| Criterion | Grade | Why |
| :--- | :---: | :--- |
| 1. Headline Totals and Aging Distribution | 2 | Every total and band amount is correct; the grade-3 banded control total (17,765.64) is missing |
| 2. Largest Single Exposures | 2 | Largest debtor and balance are correct, but "largest single overdue invoice" is factually wrong against figures.csv |
| 3. Credit Policy Guardrails | 2 | All rules correct and current (no superseded 45-day terms or 90-day hold trigger), but specific section citations are missing |
| 4. Grounding and Data Accuracy | 1 | Contains untraceable claims: the hold status and the customer's payment pledge are in neither source |
| 5. Clarity for External Bank Audience | 2 | Professional tone, clean table, jargon mostly explained; "local currency" and internal section numbers invite questions |
| **Total** | **9 / 15** | Goal band: **< 10 — Major rework required; do not distribute.** |

### Criterion notes (quoted lines)

**1. Headline Totals and Aging Distribution — 2.**
Earns 2: "Customers owe Copperleaf **36,878.25** across 40 outstanding invoices" (line 7), the table rows "Not yet due 18,028.55 / 1–30 days 12,441.91 / 31–60 days 3,908.97 / 61–90 days 1,414.76 / Over 90 days 0.00 / In dispute, not being chased 1,084.06" and "**Total past its due date: 18,849.70**" (lines 11–18) — all match figures.csv exactly (see Figure check below).
Loses 3: "Total past its due date: 18,849.70 (the five overdue bands above plus the disputed amount, which is held out of the bands while the dispute is open)" distinguishes the disputed balance only conceptually; the separate banded control total 17,765.64 that grade 3 asks for is not stated.

**2. Largest Single Exposures — 2, with a factual error.**
Earns 2: "**Largest customer balance:** Harbourline Hotels Group, **10,211.79** across five invoices" (line 22) — 10,211.79 is the correct sum of Harbourline's five open invoices.
Loses 3: no top-5 concentration list.
Factual error the rubric does not credit: "**Largest single overdue invoice:** Harbourline's **INV-4141, 1,414.76, 72 days past due**" (line 23). In figures.csv, INV-4141 is the *oldest* overdue invoice, not the largest: INV-4224 (Westgate College Catering, 3,037.99, 15 days) is the largest single overdue invoice, and INV-4207 (2,852.39) and INV-4193 (2,583.78) are also bigger. goal.md repeats the same labelling, but the source file wins. The follow-up claim "— the only invoice more than 60 days overdue" is correct.

**3. Credit Policy Guardrails — 2.**
Earns 2: "Standard terms are **30 days** from invoice date" (policy 2.1), "An account goes **on hold** when any invoice is more than 60 days overdue, or the balance is more than 10 percent over the customer's credit limit" (4.1), "no new orders are delivered on credit" (4.2), and "chased at **7, 21, 35, 45 and 60 days** past due" (5.1) — no superseded version-3.2 rule (45-day terms, 90-day hold trigger) appears. The governance detail on line 28 ("Holds are proposed by the Credit Controller, approved by the Finance Manager (the Owner is told the same day for limits above 10,000), and lifted only when the cause is cleared or a written payment plan is agreed") is grade-3 content (4.3–4.4).
Loses 3: "with correct section citations" is not met — the only citation is the heading "credit policy, section 4 and 5" (line 25), which doesn't even cover the 30-day terms (section 2.1). Also line 27 "45-day final notices and holds are approved by the Finance Manager" blurs policy 11: the 45-day final notice is *signed and sent* by the Finance Manager; the hold is what she *approves*.

**4. Grounding and Data Accuracy — 1.**
Grade 1 is triggered by "unreferenced claims": line 29 "the hold is proposed and awaits the Finance Manager's approval. Harbourline has written that it expects to pay all open invoices by the end of November, or in two agreed parts." Neither statement is in figures.csv or in the policy, and the Sources line (line 37) names only those two files — so the claims are untraceable. The grade-2 requirement "all policy statements cite specific sections" is also not met. Every *figure* in the summary does trace correctly (see below), so this is about claims, not numbers.

**5. Clarity for External Bank Audience — 2.**
Earns 2: professional tone, clean single table, "In dispute, not being chased" (line 16) explained by "held out of the bands while the dispute is open" (line 18), and the closing note "This is a draft for review; nothing here has been sent to the bank or to any customer" (line 35).
Loses 3: "**All figures are in Copperleaf's local currency.**" (line 3) names no currency, so a bank reader must ask; the internal reference "credit policy, section 4 and 5" (line 25) is internal shorthand a bank manager would have to ask about; and the top block gives the position but not the decision-relevant points (e.g., that one customer already meets a hold trigger).

### Figure check against figures.csv

| Figure / claim in the summary | figures.csv | Result |
| :--- | :--- | :---: |
| Total owed 36,878.25 | Sum of `amount_open`, all 40 rows (18,028.55 + 18,849.70) | ✓ |
| 40 outstanding invoices | 40 rows | ✓ |
| Not yet due 18,028.55 | Sum of the 24 "not yet due" rows | ✓ |
| 1–30 days 12,441.91 | Sum of the 1–30 band (11 invoices) | ✓ |
| 31–60 days 3,908.97 | 1,115.12 + 2,583.78 + 210.07 | ✓ |
| 61–90 days 1,414.76 | INV-4141, the only 61–90 row | ✓ |
| Over 90 days 0.00 | No rows | ✓ |
| Disputed 1,084.06 | INV-4199 (row marked "disputed") | ✓ |
| Total overdue 18,849.70 | 17,765.64 (banded) + 1,084.06 (disputed) | ✓ |
| Harbourline 10,211.79 across five invoices | 1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74 | ✓ |
| INV-4141, 1,414.76, 72 days | Row INV-4141: amount and days correct | ✓ figures / ✗ label (largest overdue is INV-4224, 3,037.99) |
| "the only invoice more than 60 days overdue" | Maximum `days_overdue` is 72 | ✓ |
| "No customer is more than 90 days overdue; the oldest chased invoice is 72 days" | No row over 90; max 72 | ✓ |
| "the hold is proposed and awaits the Finance Manager's approval" | Not in figures.csv, not in policy | ✗ untraceable |
| "expects to pay all open invoices by the end of November, or in two agreed parts" | Not in figures.csv, not in policy | ✗ untraceable |

### The three changes that would improve it most

1. **Trace or drop the two untraceable claims on line 29.** Either add the source they come from (for example the customer's email or Rosa's decision note) and name it in the Sources line, or keep only the derivable fact that Harbourline *meets* the 60-day hold trigger and remove "the hold is proposed and awaits approval" and the payment pledge. This is the only criterion at grade 1, and it is the only one that must reach at least 2 before the rounds can stop.
2. **Fix "Largest single overdue invoice."** INV-4141 is the *oldest* overdue invoice and the only one in the 61–90 band. The largest single overdue invoice is INV-4224 at 3,037.99. Relabel INV-4141 ("oldest overdue invoice") or replace it with INV-4224 — and note that goal.md repeats the same labelling, so the goal needs the same fix.
3. **Cite the specific policy section next to each statement and add the banded control total.** Replace the heading's "section 4 and 5" with per-item citations (2.1 terms; 4.1 hold trigger; 4.2 effect; 4.3–4.4 governance; 5.1 chase schedule; 6.2 disputes), correct "approved" to "signed and sent" for the 45-day final notice, and state the banded overdue total 17,765.64 alongside the disputed 1,084.06 so criterion 1 can reach 3.

**Next:** criterion 4 is at 1, so round 2 is required (stop when every criterion is at least 2, or after three rounds).
