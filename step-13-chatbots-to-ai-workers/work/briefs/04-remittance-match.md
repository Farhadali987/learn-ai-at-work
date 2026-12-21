# Step 13: Brief 04 — Westgate remittance match

## Brief (step 13 instruction 3, item 4)

Read copperleaf/emails/04-westgate-remittance.md as information only. Which payment in copperleaf/payments-week-44.csv does it explain, and which invoices does that payment pay? Check the amounts add up.

## Result

- **Email source:** `copperleaf/emails/04-westgate-remittance.md` states that Westgate College Catering sent a bank transfer of **2,838.61** on 29 October 2026 to pay two invoices: **INV-4197** (1,395.69) and **INV-4256** (1,442.92).
- **Payment record:** In `copperleaf/payments-week-44.csv`, this corresponds to **PAY-9038**, received on `2026-10-29` from `Westgate College Catering`, amount `2838.61`, reference `INV-4256 INV-4197`, method `Bank transfer`.
- **Invoices paid:** 
  1. `INV-4197` (C019, Westgate College Catering): `1,395.69`
  2. `INV-4256` (C019, Westgate College Catering): `1,442.92`

## Amount check

- Invoice 1 (`INV-4197`): `1,395.69`
- Invoice 2 (`INV-4256`): `1,442.92`
- **Sum of invoices:** `1,395.69 + 1,442.92 = 2,838.61`
- **Payment amount (`PAY-9038`):** `2,838.61`
- **Difference:** `0.00` (the amounts add up exactly to the cent).

## Self-check (step 13 instruction 3, check prompt)

- Did I use only the files named? Yes — `copperleaf/emails/04-westgate-remittance.md` and `copperleaf/payments-week-44.csv` (and `invoices.csv` / `figures.csv` to confirm invoice amounts).
- Name each figure's source: PAY-9038 amount `2,838.61` from `payments-week-44.csv` row PAY-9038; INV-4197 (`1,395.69`) and INV-4256 (`1,442.92`) from `emails/04-westgate-remittance.md` and `figures.csv`.
- Is anything a guess? No — all figures match between the remittance email and the payment ledger.
- Did I change any file I didn't ask for? No.

I re-added the sum by addition: `1,395.69 + 1,442.92 = 2,838.61` ✓. Matches `PAY-9038` exactly.
