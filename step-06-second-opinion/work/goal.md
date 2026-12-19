# Goal and Grading Guide: One-Page Receivables Summary for the Bank

**Context:** Copperleaf Supply, Monday 2 November 2026.
**Audience:** Copperleaf's bank manager / credit risk team.
**Source files:** `step-04-three-deliverables/work/claude/figures.csv` (or safety-net `step-05-behind-the-screen/start/figures.csv`) and `copperleaf/policies/credit-and-collections-policy.md`.
**Deliverable:** A clear, one-page executive summary of outstanding customer balances and collection governance.

---

## The Goal

Deliver a concise, one-page briefing that gives the bank full visibility into Copperleaf's accounts receivable position on 2 November 2026. The reader must immediately see total exposure, aging breakdown, major account concentrations, and the policy guardrails protecting the company's working capital — written in plain financial terms without internal shorthand.

---

## Grading Rubric (5 Criteria, Max Score 15)

### 1. Headline Totals and Aging Distribution
- **Grade 1 (Not yet):** Total owed or overdue breakdown is missing, inconsistent with `figures.csv`, or includes unverified estimates.
- **Grade 2 (Meets):** Correctly states total open receivables (36,878.25), not-yet-due balance (18,028.55), total overdue (18,849.70), and lists exact amounts across age bands (1–30, 31–60, 61–90, over 90, and disputed).
- **Grade 3 (Exceeds):** All Meets requirements, plus clearly distinguishes between the regular banded overdue total (17,765.64) and the separate disputed balance (1,084.06) held out of bands per policy 6.2, matching control totals exactly.

### 2. Largest Single Exposures and Risk Concentration
- **Grade 1 (Not yet):** Omits major customer balances or misidentifies the largest single exposure.
- **Grade 2 (Meets):** Identifies Harbourline Hotels Group (C001) as the largest debtor (10,211.79 total open), identifies INV-4224 (Westgate College Catering, 3,037.99) as the largest single overdue invoice, and identifies INV-4141 (1,414.76, 72 days) as the oldest overdue invoice / only invoice in the 61–90 band.
- **Grade 3 (Exceeds):** All Meets requirements, plus identifies top balance concentrations (e.g., top 5 accounts) and explicitly highlights that Harbourline is the only account with a balance in the 61–90 day band.

### 3. Credit Policy Guardrails and Action Triggers
- **Grade 1 (Not yet):** References outdated rules (e.g., 45-day terms, 90-day hold trigger) or fails to explain what happens to late accounts.
- **Grade 2 (Meets):** Explains standard 30-day terms (2.1), the 60-day/10%-over-limit credit hold trigger (4.1), hold effects (4.2), and the reminder escalation path (5.1), with correct section citations.
- **Grade 3 (Exceeds):** All Meets requirements, plus details strict approval governance (Credit Controller proposes, Finance Manager approves hold, Owner notified for limits >10k per 4.3; hold lifted only on cleared cause or written plan per 4.4).

### 4. Grounding and Data Accuracy
- **Grade 1 (Not yet):** Contains retyped numbers that diverge from `figures.csv`, unreferenced claims, or guesses about unallocated funds.
- **Grade 2 (Meets):** Every figure traces exactly to `figures.csv`, and all policy statements cite specific sections of Credit and Collections Policy v4.0.
- **Grade 3 (Exceeds):** All Meets requirements, plus explicitly names `figures.csv` and Policy v4.0 as source files and confirms no numbers were rounded or modified.

### 5. Clarity for External Bank Audience
- **Grade 1 (Not yet):** Uses unparsed internal jargon, incomplete tables, or unexplained internal codes that a bank analyst would have to ask about.
- **Grade 2 (Meets):** Professional tone, structured layout, clean tables, and zero unexplained internal jargon (e.g., explains "disputed" vs. "overdue", defines unallocated payments).
- **Grade 3 (Exceeds):** Executive-ready structure fitted strictly to one page, with a clear summary block at the top enabling a credit officer to make a decision in under two minutes without requiring follow-up questions.

---

### Overall Score Calculation
- **Total Points:** Sum of 5 criteria (Range: 5 to 15)
- **Status:**
  - **13–15 points:** Approved for bank presentation.
  - **10–12 points:** Minor revisions required before sharing.
  - **< 10 points:** Major rework required; do not distribute.
