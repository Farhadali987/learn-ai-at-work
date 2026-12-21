# Step 12: Harbourline Hotels Group Decision Note

**To:** Rosa, Finance Manager; Amira, Owner and Managing Director  
**From:** [Your Name], Finance Team  
**Date:** Monday 2 November 2026  
**Subject:** Harbourline Hotels Group (C001) — Credit Hold Decision

---

## The Decision

Place Harbourline Hotels Group (C001) on credit hold effective today. Stop new credit deliveries until a written payment plan is signed by Harbourline and approved by Rosa.

**Who makes it:** I, the Credit Controller, propose the hold under policy 4.3 ("The Credit Controller proposes a hold"). Rosa, the Finance Manager, approves it under policy 4.3 ("The Finance Manager approves it"). Amira, the Owner, is told the same day under policy 4.3 ("For a customer whose limit is above 10,000, the Owner is told the same day"). Harbourline's limit is 25,000, which is above 10,000 (claims.md row 4).

**Decision rationale:** Under policy 4.1, an account is placed on hold when any invoice is more than 60 days overdue. Harbourline's invoice INV-4141 is 72 days overdue (claims.md row 1), so the hold rule is triggered. This is mandatory, not optional.

---

## The Facts

Each fact below comes from claims.md and its source row. None of these depend on Harbourline's email (which is treated as an assumption, not a checked fact).

| Fact | Source | claims.md row | Verified? |
|------|--------|---------------|-----------|
| INV-4141 is 72 days overdue on 2 November 2026 | invoices.csv row INV-4141 (due date 2026-08-22) | row 1 | [ ] |
| INV-4141's due date is 2026-08-22 | invoices.csv row INV-4141 | row 2 | [ ] |
| Harbourline's total open balance is 10,211.79 (five open invoices) | figures.csv (C001 open invoices) | row 3 | [ ] |
| Harbourline's credit limit is 25,000 | customers.csv row C001 | row 4 | [ ] |
| Harbourline's account status is "Active - under review" | customers.csv row C001 | row 5 | [ ] |
| Harbourline's balance is about 40.8% of its credit limit | figures.csv + customers.csv | row 6 | [ ] |
| The account is not over its credit limit | figures.csv + customers.csv | row 7 | [ ] |
| Policy 4.1: any invoice more than 60 days overdue places an account on hold | credit-and-collections-policy.md section 4.1 | row 9 | [ ] |
| Policy 4.2: while an account is on hold, no new orders are delivered on credit | credit-and-collections-policy.md section 4.2 | row 12 | [ ] |
| Only the Finance Manager may lift a hold (4.4) | credit-and-collections-policy.md section 4.4 | row 21 | [ ] |

---

## Options Considered

| Option | What the policy says |
|--------|---------------------|
| **A. Continue delivering** | Policy 4.2: "While an account is on hold, no new orders are delivered on credit." Since the account meets the hold rule (4.1), continuing deliveries means not enforcing the hold — which departs from the policy. |
| **B. Place on hold now** | Policy 4.1 mandates a hold when any invoice exceeds 60 days overdue. Compliant. |
| **C. Hold with a route to lift it** | Policy 4.4: "Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed." Compliant — a signed payment plan allows Rosa to lift the hold immediately. |

---

## Recommendation

**Recommendation: Place Harbourline on hold now (Option B), but simultaneously send them a formal two-part payment plan — half in November, half in December — for signature. Rosa may lift the hold immediately upon receipt of the signed agreement (policy 4.4).**

**Why:** The 60-day rule in 4.1 is mandatory and applies because INV-4141 is 72 days overdue. Ignoring it would set a precedent of ad-hoc exceptions across Copperleaf's accounts. However, Harbourline's balance is only 40.8% of its 25,000 limit (claims.md rows 6–7), so the risk is administrative delay, not insolvency. A signed payment plan, approved by Rosa under 4.4, lets us resume deliveries quickly while protecting Copperleaf's credit discipline.

---

## Assumptions (labelled)

The following are not checked facts; they are what Harbourline says in its email (emails/01-harbourline-payment-delay.md):

- Claims.md row 13: Harbourline moved to a new finance system in August and supplier payments are being held while it checks supplier records.
- Claims.md row 14: Harbourline expects to pay all open Copperleaf invoices by the end of November.
- Claims.md row 15: Harbourline would like a two-part payment plan, half in November and half in December.
- Claims.md row 16: Harbourline's three hotels are fully booked through December and relies on Copperleaf's weekly orders.

These are **assumptions**, not verified facts. They explain why Harbourline is late but do not override the mandatory hold rule in policy 4.1.

---

## What Would Change This Recommendation

- If Harbourline refuses to sign the formal two-part payment agreement, the account must remain on hold.
- If Harbourline signs the plan but misses the first November instalment, the hold must be reinstated immediately.
- If any additional Harbourline invoice crosses 60 days overdue before a plan is signed, the hold is unaffected but the urgency of a plan increases.

---

## Objections Considered (from the counter-argument)

1. **Objection:** Placing Harbourline on hold damages a relationship with a solvent customer (balance only 40.8% of limit).  
   **Answer:** Accepted. The note acknowledges Harbourline is well within its limit. However, policy 4.1 is mandatory on the 60-day trigger, and the hold is a mechanism to force a signed payment plan (4.4), not a permanent termination. December deliveries can resume immediately once Harbourline signs.

2. **Objection:** The 60-day rule ignores commercial reality during peak season.  
   **Answer:** Rejected. Policy 4.1 makes no exception for peak seasons. The remedy is inside the policy: a signed written payment plan allows Rosa to lift the hold under 4.4.

3. **Objection:** Stopping deliveries creates a self-fulfilling default risk.  
   **Answer:** Addressed by offering the immediate route to resume deliveries upon signing. Supply interruption only continues while Harbourline declines to sign a binding agreement.

4. **Objection:** Harbourline sent a good-faith explanation and should be trusted.  
   **Answer:** Harbourline's email statements are assumptions (rows 13–16), not verified facts. They are treated as "what Harbourline says," not evidence that overrides policy 4.1. Trust must be formalised into a binding written agreement before credit continues past 60 days overdue.

---

## Departure from Policy

**None.** The recommendation fully complies with policy 4.1 (hold triggered at >60 days), 4.2 (no credit deliveries while on hold), 4.3 (Credit Controller proposes, Finance Manager approves, Owner told same day for limits above 10,000), and 4.4 (Finance Manager may lift a hold when a written payment plan is agreed). There is no departure from policy.

---

## Fact-to-Claims Trace (below the note)

Every fact and figure in the note above, mapped to claims.md:

| Fact / figure in note | comes from claims.md row | Checked? |
|-----------------------|-------------------------|----------|
| INV-4141 is 72 days overdue | row 1 | [ ] |
| INV-4141 due date 2026-08-22 | row 2 | [ ] |
| Total open balance 10,211.79 (five invoices) | row 3 | [ ] |
| Credit limit 25,000 | row 4 | [ ] |
| Account status "Active - under review" | row 5 | [ ] |
| Balance ~40.8% of limit | row 6 | [ ] |
| Not over credit limit | row 7 | [ ] |
| Policy 4.1 hold rule | row 9 | [ ] |
| Policy 4.2 no credit on hold | row 12 | [ ] |
| Only Finance Manager may lift hold | row 21 | [ ] |

**None of the rows above has been marked Checked? yet.** Every one needs the learner to verify it themselves: open figures.csv, filter to C001, add up the open invoices; work out 72 days from 2026-08-22 to 2 November 2026; open customers.csv row C001; open the policy sections. Fill in Checked? in claims.md only after doing each check yourself.

Assumptions in the note (rows 13–16) have no checked row by design — they come from Harbourline's email only.
