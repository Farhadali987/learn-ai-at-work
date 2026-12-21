# copperleaf-month-end

Use when running Copperleaf Supply's month-end receivables report: the standing
job that builds the October (or any month's) report from the client files,
the checked corrections, and the standing instructions. Not for answering a
customer's question, drafting an individual reminder, or anything that sends
a message.

## Steps

1. **Read the standing instructions.** Open
   `step-09-month-end-setup/work/month-end/instructions.md` and the policy
   `copperleaf/policies/credit-and-collections-policy.md` (version 4.0).
   These say which inputs the run reads and which payments a person has
   already confirmed.

2. **Run the script with the run date.** Run
   `step-09-month-end-setup/work/month-end/build_report.py` with the run
   date as the first argument, for example
   `python build_report.py 2026-11-02` for the first working morning of
   November. It writes
   `step-09-month-end-setup/work/month-end/october-report.md`.

3. **Check the report's totals add up.** In the report, open before payments
   minus applied equals open now, and the five band totals plus the disputed
   total equal open now. If a total does not add up, stop and say which line
   fails; do not patch a figure by hand.

4. **List anything unallocated or needing a person.** Read the report's
   "Unallocated payments" and "Needs a person" sections and repeat them in
   your reply, so the person checking the report sees them first.

5. **Stop.** Do not change any input, do not apply a payment that the files
   or `corrections.csv` do not confirm (policy 8.1), do not add a correction
   row yourself, and **never send**: the report is a draft, and a person
   reads and signs every customer message (policy 5.3).

## Sources each step names

- Step 1: `instructions.md`, `credit-and-collections-policy.md` v4.0.
- Step 2: `build_report.py`, the run date.
- Step 3: the report's Control totals and band tables.
- Step 4: the report's "Unallocated payments" and "Needs a person" sections.
- Step 5: policies 8.1 and 5.3, and `corrections.csv` (a person's
  confirmation file; the skill does not write to it).
