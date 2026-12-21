# Standing instructions: Copperleaf's month-end receivables report

These are the standing instructions for Copperleaf's month-end receivables report.
They apply to every run of the job, whoever runs it. The report is a DRAFT: it is
never sent to anyone; a person checks it and signs it (policy 5.3).

## Inputs (read only these, on every run)

- `copperleaf/invoices.csv` — the invoices.
- `copperleaf/payments-week-44.csv` — the payments received in the last week.
- `copperleaf/customers.csv` — customers, their credit limits and payment terms.
- `copperleaf/policies/credit-and-collections-policy.md` — the policy, version 4.0.
- `work/month-end/corrections.csv` — the payments a person has confirmed, one row
  per confirmed application (a payment may have several rows, one per invoice it pays).

## Rules

1. **Apply a payment only on an exact match.** A payment is applied to an invoice
   only when the payer, the reference and the amount all match one open invoice exactly.
2. **Or when `corrections.csv` confirms it.** A payment that does not match exactly is
   applied only when `corrections.csv` has a row confirming what it pays (policy 8.1: a
   person has confirmed it).
3. **Hold everything else as unallocated.** Any payment that is neither an exact match
   nor a confirmed correction stays in the unallocated pool. It is never applied by
   guesswork (policy 8.1).
4. **Age every open invoice as of the run date.** The run date is the first working
   morning of the following month (for this run, Monday 2 November 2026).
5. **Keep disputed invoices out of the bands.** A disputed invoice is not counted in the
   open balance or the age bands; it is shown as its own disputed total (policy 6.2).

## What each run's report must say

At the top of the report:

- which files it used and which policy version (name each file, and version 4.0), and
- the run date.

Then the control totals:

- **Open before payments:** total open on the open invoices, before this run's confirmed
  payments are applied.
- **Applied:** total of the payments applied on this run (exact matches plus confirmed
  corrections).
- **Open now:** total open after those payments are applied.
- **Unallocated:** total of the payments held in the unallocated pool.

Then the rest of the report as the skill's steps define: totals by age band (disputed
kept out), the disputed total on its own, the unallocated payments and their total, the
five largest balances against their credit limits, the accounts that meet the hold rule
(policy 4.1), and the invoices at the 45-day final-notice stage (policy 5.1).

## Never

- A run of this job sends nothing to a customer, the bank or anyone outside Copperleaf;
  it only writes the draft report (policy 5.3).
- A run never changes the inputs or `corrections.csv`; corrections are added only by a
  person.
- A run never invents a figure or a payment history; every number traces to one of the
  five inputs above.
