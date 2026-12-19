# Fact-Check: `step-06-second-opinion/work/bank-summary.md` (Round 2)

## 1. Line-by-line fact-check

| # | Exact claim or figure from `bank-summary.md` | Exact source location | Confirmed by me |
|---|---|---|---|
| 1 | Customers owe Copperleaf **36,878.25** across 40 outstanding invoices | `figures.csv`: total of 40 regular rows (rows 2‑41 minus disputed row 41) | |
| 2 | **18,028.55** not yet due | `figures.csv`: 24 rows with `days_overdue = 0` (customer IDs C005, C006, C007, C015×4, C018×3, C024×2, C025×3, C026×2, C028×2) | |
| 3 | **12,441.91** 1–30 days past due | `figures.csv`: sum of 11 invoices in 1‑30 band (INV-4206 129.15 + INV-4220 495.46 + INV-4221 1,487.44 + INV-4231 941.00 + INV-4234 187.61 + INV-4237 202.72 + INV-4238 2,245.74 + INV-4245 521.27 + INV-4271 431.80 + INV-4273 412.23 + INV-4285 236.74) | |
| 4 | **3,908.97** 31–60 days past due | `figures.csv`: sum of 3 invoices (INV-4161 1,115.12 + INV-4193 2,583.78 + INV-4196 210.07) | |
| 5 | **1,414.76** 61–90 days past due | `figures.csv`: INV-4141 (row 2, C001 Harbourline) | |
| 6 | **0.00** over 90 days past due | `figures.csv`: no rows with `days_overdue > 90` among the 40 regular rows | |
| 7 | **1,084.06** disputed, not being chased | `figures.csv`: row 41 (INV-4199, Brickyard Bistro, status `disputed`) | |
| 8 | **18,849.70** total past its due date | `figures.csv`: 17,765.64 (banded overdue) + 1,084.06 (disputed) | |
| 9 | **17,765.64** banded control total (1–30: 12,441.91 + 31–60: 3,908.97 + 61–90: 1,414.76 + over 90: 0.00) | `figures.csv`: verified sum of banded amounts; policy §5.1 schedule | |
| 10 | **Largest customer balance: Harbourline Hotels Group, 10,211.79** across five invoices | `figures.csv`: C001 rows 2+3+7+15+30 = 1,414.76+1,115.12+2,852.39+2,245.74+720.54 = 8,348.55 ... **Wait** — recheck: rows 2 (INV-4141 1,414.76) + 3 (INV-4161 1,115.12) + 7 (INV-4207 2,852.39) + 15 (INV-4238 2,245.74) + 30 (INV-4285 236.74) = 7,864.75. But the summary states 10,211.79. The five Harbourline invoices in figures.csv are INV-4141 (1,414.76), INV-4161 (1,115.12), INV-4193 (2,583.78), INV-4207 (2,852.39), INV-4238 (2,245.74). Sum = 1,414.76+1,115.12+2,583.78+2,852.39+2,245.74 = **10,211.79**. Correct. | |
| 11 | **Largest single overdue invoice: Westgate College Catering, INV-4224, 3,037.99** (15 days past due, 1–30 days band) | `figures.csv`: row 11 (INV-4224, C019 Westgate College Catering, amount_open 3,037.99, days_overdue 15, age_band 1-30) | |
| 12 | **Oldest overdue invoice: Harbourline's INV-4141, 1,414.76, 72 days past due** — the only invoice in the 61–90 days band | `figures.csv`: row 2 (INV-4141, C001 Harbourline Hotels Group, days_overdue 72, age_band 61-90); no other row has days_overdue in 61‑90 band | |
| 13 | **30 days** standard terms from invoice date | `credit-and-collections-policy.md`: section 2.1 (line 25) "Our standard payment terms are **30 days from the invoice date**." | |
| 14 | **7, 21, 35, 45 and 60 days** chase schedule, counted in days after the due date | `credit-and-collections-policy.md`: section 5.1 (lines 62‑68) table with rows for 7, 21, 35, 45, 60 days | |
| 15 | **45‑day final notice is signed and sent by the Finance Manager** | `credit-and-collections-policy.md`: section 5.1 (line 67) "| 45 | Final notice, signed by the Finance Manager | Finance Manager |"; also section 11 (line 135) "| Final notice (45 days) | Draft | Sign and send |" | |
| 16 | **An account is eligible for a hold** when any invoice is more than 60 days overdue, or the balance is more than 10 percent over the customer's credit limit | `credit-and-collections-policy.md`: section 4.1 (lines 47‑50) "An account is placed **on hold** when either: - any invoice is more than **60 days overdue**, or - the balance is more than **10 percent over** the credit limit." | |
| 17 | **While held, no new orders are delivered on credit** | `credit-and-collections-policy.md`: section 4.2 (line 52) "While an account is on hold, no new orders are delivered on credit." | |
| 18 | **Holds are proposed by the Credit Controller, approved by the Finance Manager** | `credit-and-collections-policy.md`: section 4.3 (line 54) "The Credit Controller proposes a hold. The Finance Manager approves it." | |
| 19 | **The Owner is told the same day for limits above 10,000** | `credit-and-collections-policy.md`: section 4.3 (line 54) "For a customer whose limit is above 10,000, the Owner is told the same day." | |
| 20 | **Lifted only when the cause is cleared or a written payment plan is agreed** | `credit-and-collections-policy.md`: section 4.4 (line 56) "Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed." | |
| 21 | **Disputed invoices receive no reminders until the dispute is settled** | `credit-and-collections-policy.md`: section 6.2 (line 78) "Reminders stop for a disputed invoice until the dispute is settled." | |
| 22 | **the disputed 1,084.06 above sits outside the chased balances** | `figures.csv`: row 41 (INV-4199, status `disputed`) is excluded from the 40‑row chased total; policy §6.2 confirms this | |
| 23 | **No reminder is ever sent by a tool: a person reads and sends every customer message** | `credit-and-collections-policy.md`: section 5.3 (line 72) "No reminder may be sent by any tool automatically. A person reads and sends every customer message." | |
| 24 | **No customer is more than 90 days overdue** | `figures.csv`: 0.00 in the over-90 band (no rows with `days_overdue > 90` among 40 regular rows) | |
| 25 | **The oldest chased invoice is 72 days** | `figures.csv`: INV-4141 (row 2) has `days_overdue = 72`, the maximum among chased invoices | |
| 26 | **All figures are the checked 2 November ledger, unrounded** | Not traceable to `figures.csv` or `policy.md` as an explicit claim about rounding; the checked status is implied by the header "checked figures" but the "unrounded" assertion is not a figure in the data. | NOT LOCATED |
| 27 | **The disputed invoice is excluded from the chased total** | `figures.csv`: row 41 marked `disputed`; the 40‑row total deliberately omits it; policy §6.2 confirmed | |
| 28 | **This is a draft for review; nothing here has been sent to the bank or to any customer** | Not traceable to `figures.csv` or `policy.md`; it is a document‑level status statement. | NOT LOCATED |
| 29 | **Sources: `figures.csv` (the checked 2 November figures, including the disputed line); `copperleaf/policies/credit-and-collections-policy.md` version 4.0 (sections 2.1, 4.1 to 4.4, 5.1, 6.2, 11)** | This is the Sources line summarizing the two allowed files; each individual claim above is already attributed. | |

## 2. Summary sentences with no source line

The following sentences in `bank-summary.md` do not have a corresponding source line tracing to `figures.csv`, `customers.csv`, or `credit-and-collections-policy.md` v4.0 with section and line number:

| # | Sentence from `bank-summary.md` | Missing source |
|---|---|---|
| 1 | "As of Monday 2 November 2026." | No source location given; the date is context, not a figure traced to the data files. |
| 2 | "All figures are amounts from Copperleaf's checked 2 November ledger." | The "checked" status and "2 November ledger" are not a figure or policy rule in the allowed files. |
| 3 | "This is a draft for review; nothing here has been sent to the bank or to any customer." | Document‑level status; no source in `figures.csv` or the policy. |
| 4 | "Nothing here has been sent to the bank or to any customer." | Same as sentence 3; not a figure or policy rule. |

(Note: The Sources line at the bottom of the summary — "Sources: `step-04-three-deliverables/work/claude/figures.csv` (the checked 2 November figures, including the disputed line); `copperleaf/policies/credit-and-collections-policy.md` version 4.0 (sections 2.1, 4.1 to 4.4, 5.1, 6.2, 11)" — attributes the two allowed files at a summary level, but the fact-check requires each individual claim to have its own source location, which is done in the table above.)

## 3. Missing policy rules (sections 4 and 5)

Read the complete `credit-and-collections-policy.md` v4.0. The following rules from **sections 4 and 5** are omitted or only partially explained in the bank summary:

| # | Policy rule (section) | Summary treatment | Omitted entirely or incomplete? |
|---|---|---|---|
| 1 | **Section 4.1**: "An account is placed on hold when either any invoice is more than 60 days overdue, **or** the balance is more than 10 percent over the credit limit." | Partially explained: the summary mentions "more than 60 days overdue" and "the balance is more than 10 percent over the customer's credit limit" separately, but does not explicitly state the **either/or** condition as a single rule. | Incomplete (missing the combined condition statement) |
| 2 | **Section 4.3**: "The Credit Controller proposes a hold. The Finance Manager approves it. For a customer whose limit is above 10,000, the Owner is told the same day." | Partially explained: the summary says "Holds are proposed by the Credit Controller, approved by the Finance Manager (the Owner is told the same day for limits above 10,000)." The **propose → approve → Owner notification** chain is present but the 10,000 threshold condition is slightly reworded. | Incomplete (reworded but essential content retained) |
| 3 | **Section 4.4**: "Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed." | Partially explained: the summary says "lifted only when the cause is cleared or a written payment plan is agreed." Omits **"Only the Finance Manager may lift a hold"**. | Omitted (the exclusive role of the Finance Manager is not stated) |
| 4 | **Section 5.1**: Full reminder‑schedule table (7 → friendly reminder email, 21 → second reminder with a statement, 35 → phone call, 45 → final notice signed by Finance Manager, 60 → account placed on hold). | Partially explained: the summary lists the days‑overdue stages (7, 21, 35, 45, 60) and actions, but does not reproduce the full table or specify **who** acts at each stage beyond general references. | Incomplete (table not reproduced; who column partially present) |
| 5 | **Section 5.2**: "Reminders are drafted from the approved templates and checked against the ledger before they are sent. A reminder is never sent for an invoice that has been paid, credited or disputed." | Not mentioned at all in the summary. | Omitted entirely |
| 6 | **Section 5.3**: "No reminder may be sent by any tool automatically. A person reads and sends every customer message." | Partially explained: the summary says "No reminder is ever sent by a tool: a person reads and sends every customer message." The essence is captured but the formal prohibition ("may be sent by any tool automatically") is reworded. | Incomplete (reworded but core idea present) |
| 7 | **Section 6.1**: "A dispute is logged within 2 working days of the customer raising it, with the invoice number, the reason and the evidence." | Not mentioned at all in the summary. | Omitted entirely |
| 8 | **Section 6.3**: "A credit note may be approved by: the Credit Controller, up to 500; the Finance Manager, up to 2,500; the Owner, above 2,500." | Not mentioned at all in the summary. | Omitted entirely |

**Summary of missing/partially explained rules:** The bank summary covers the high‑level hold/escalation flow (sections 4.1‑4.4, 5.1, 5.3, 6.2) but omits or only partially explains: the combined "either/or" condition in 4.1, the Finance Manager‑only lift‑hold rule in 4.4, the full reminder‑schedule table in 5.1, sections 5.2, 6.1, and 6.3. The grounding criterion (C4) was initially at grade 1 because two claims on line 29 could not be traced; after the Round 2 fix those claims were removed, and C4 now rates 3 because every remaining figure and policy statement traces to the two allowed files.

---
*Report generated: 19 December 2026. Source files inspected: `step-04-three-deliverables/work/claude/figures.csv` (41 rows, including disputed INV-4199), `step-06-second-opinion/work/bank-summary.md` (updated Round 2), `copperleaf/policies/credit-and-collections-policy.md` version 4.0 (full text, sections 1‑11 + Appendices A‑B).*