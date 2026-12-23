# Stage 1 — Payments matched

Run of `work/brief.md`, stage 1 (Match payments), as of **Monday 2 November 2026**.
Sources: `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv` (the invoice ledger), `copperleaf/customers.csv` (credit limits and names only), and the confirmed allocations in `step-09-month-end-setup/work/month-end/corrections.csv`.

## Control totals (re-add these first)

| Measure | Value |
| --- | --- |
| Payment rows in this file | **42** |
| Total received this week | **31,367.91** |
| — Matched (applied or confirmed) | 37 rows · 28,777.70 |
| — Needs a person | 5 rows · 2,590.21 |

The 37 "matched" rows include 4 **confirmed allocations** from the step 9 corrections file (PAY-9035, 9036, 9037, 9038) — applied exactly the way Rosa and Ben confirmed, not re-guessed (brief, Context). Amounts are as recorded, never rounded.

## One row per payment

| Payment | Customer | Reference | Amount | Invoice applied to | Status | Rows used |
| --- | --- | --- | --- | --- | --- | --- |
| PAY-9001 | Sunny Side Diner (C022) | INV-4215 | 792.45 | INV-4215 | **Needs a person** — duplicate | invoices INV-4215; payments PAY-9001 + PAY-9039 |
| PAY-9002 | Bluebell Tea House (C016) | INV-4258 | 401.77 | INV-4258 | Matched | invoices INV-4258 |
| PAY-9003 | Peppercorn Noodle Bar (C028) | INV-4216 | 520.91 | INV-4216 | Matched | invoices INV-4216 |
| PAY-9004 | Greenway Office Cafés (C029) | INV-4255 | 1,637.58 | INV-4255 | Matched | invoices INV-4255 |
| PAY-9005 | Tall Pines Lodge (C012) | INV-4259 | 1,678.28 | INV-4259 | Matched | invoices INV-4259 |
| PAY-9006 | Corner Cup Coffee Co. (C026) | INV-4260 | 467.51 | INV-4260 | Matched | invoices INV-4260 |
| PAY-9007 | Station Square Kiosks (C018) | INV-4235 | 270.69 | INV-4235 | Matched | invoices INV-4235 |
| PAY-9008 | Lakeview Conference Centre (C027) | INV-4252 | 1,075.65 | INV-4252 | Matched | invoices INV-4252 |
| PAY-9009 | Hilltop Golf Club (C021) | INV-4241 | 881.14 | INV-4241 | Matched | invoices INV-4241 |
| PAY-9010 | Maple Court Care Home (C024) | INV-4226 | 1,536.39 | INV-4226 | Matched | invoices INV-4226 |
| PAY-9011 | Northfield Canteen Services (C008) | INV-4248 | 1,946.95 | INV-4248 | Matched | invoices INV-4248 |
| PAY-9012 | Tall Pines Lodge (C012) | INV-4253 | 941.76 | INV-4253 | Matched | invoices INV-4253 |
| PAY-9013 | Riverside Deli (C010) | INV-4210 | 186.43 | INV-4210 | Matched | invoices INV-4210 |
| PAY-9014 | Peppercorn Noodle Bar (C028) | INV-4243 | 852.14 | INV-4243 | Matched | invoices INV-4243 |
| PAY-9015 | Quarry Lane Café (C014) | INV-4232 | 218.28 | INV-4232 | Matched | invoices INV-4232 |
| PAY-9016 | Station Square Kiosks (C018) | INV-4118 | 511.09 | INV-4118 | Matched | invoices INV-4118 |
| PAY-9017 | Driftwood Beach Café (C020) | INV-4229 | 469.86 | INV-4229 | Matched | invoices INV-4229 |
| PAY-9018 | Seven Bridges Hostel (C030) | INV-4249 | 696.54 | INV-4249 | Matched | invoices INV-4249 |
| PAY-9019 | Sunny Side Diner (C022) | INV-4246 | 765.27 | INV-4246 | Matched | invoices INV-4246 |
| PAY-9020 | Golden Crust Bakery (C011) | INV-4240 | 259.83 | INV-4240 | Matched | invoices INV-4240 |
| PAY-9021 | Olive & Thyme Kitchen (C006) | INV-4257 | 1,224.34 | INV-4257 | Matched | invoices INV-4257 |
| PAY-9022 | Brickyard Bistro (C004) | INV-4200 | 1,271.27 | INV-4200 | Matched | invoices INV-4200 |
| PAY-9023 | Driftwood Beach Café (C020) | INV-4227 | 186.25 | INV-4227 | Matched | invoices INV-4227 |
| PAY-9024 | Quarry Lane Café (C014) | INV-4239 | 174.97 | INV-4239 | Matched | invoices INV-4239 |
| PAY-9025 | Greenway Office Cafés (C029) | INV-4236 | 773.06 | INV-4236 | Matched | invoices INV-4236 |
| PAY-9026 | Morning Tide Coffee (C005) | INV-4263 | 421.62 | INV-4263 | Matched | invoices INV-4263 |
| PAY-9027 | Ember Grill House (C017) | INV-4187 | 1,467.27 | INV-4187 | Matched | invoices INV-4187 |
| PAY-9028 | Brickyard Bistro (C004) | INV-4264 | 1,318.72 | INV-4264 | Matched | invoices INV-4264 |
| PAY-9029 | Golden Crust Bakery (C011) | INV-4244 | 615.76 | INV-4244 | Matched | invoices INV-4244 |
| PAY-9030 | Hilltop Golf Club (C021) | INV-4254 | 734.17 | INV-4254 | Matched | invoices INV-4254 |
| PAY-9031 | Hilltop Golf Club (C021) | INV-4230 | 566.42 | INV-4230 | Matched | invoices INV-4230 |
| PAY-9032 | Little Fern Café (C002) | INV-4228 | 156.56 | INV-4228 | Matched | invoices INV-4228 |
| PAY-9033 | Mango Street Eatery (C013) | INV-4267 | 542.52 | INV-4267 | Matched | invoices INV-4267 |
| PAY-9034 | Riverside Deli (C010) | INV-4181 | 221.09 | INV-4181 | Matched | invoices INV-4181 |
| PAY-9035 | Bluebell Tea House (C016) | INV-4247 | 50.49 | INV-4247 (50.49 of 100.99; 50.50 stays open) | Matched — confirmed | corrections row PAY-9035 (Rosa); invoices INV-4247 |
| PAY-9036 | Station Square Kiosks (C018) | INV-4242 | 401.05 | INV-4242 (281.05 applied in full; 120.00 held unallocated, 8.1) | Matched — confirmed | corrections row PAY-9036 (Rosa); invoices INV-4242 |
| PAY-9037 | Riverside Deli (C010) | OCT STATEMENT | 495.46 | INV-4220 (in full) | Matched — confirmed | corrections row PAY-9037 (Ben); invoices INV-4220 |
| PAY-9038 | Westgate College Catering (C019) | INV-4256 INV-4197 | 2,838.61 | INV-4197 (1,395.69) + INV-4256 (1,442.92) | Matched — confirmed (combined) | corrections rows PAY-9038 (Rosa); invoices INV-4197, INV-4256 |
| PAY-9039 | Sunny Side Diner (C022) | INV-4215 | 792.45 | INV-4215 | **Needs a person** — duplicate of PAY-9001 | invoices INV-4215; payments PAY-9001 + PAY-9039 |
| PAY-9040 | Quarry Lane Café (C014) | INV-4122 | 152.91 | INV-4122 | **Needs a person** — already paid | invoices INV-4122 (status Paid, amount_paid 152.91) |
| PAY-9041 | KESTREL EVENTS LTD | KESTREL 2211 | 640.00 | — | **Needs a person** — unknown payer, no invoice reference | none in customers.csv / invoices.csv |
| PAY-9042 | Little Fern Café (C002) | INV-9999 | 212.40 | INV-9999 | **Needs a person** — invoice not in ledger | invoices.csv (INV-9999 absent) |

## Needs a person (the 5 the run will not resolve)

- **PAY-9001 / PAY-9039 — duplicate to INV-4215.** Two identical 792.45 payments from Sunny Side Diner (C022) to the same open invoice INV-4215 (792.45). Applying both overpays it by 792.45. A person chooses the true payment; the other is held unallocated (8.1). Not applied by guesswork.
- **PAY-9040 — already-paid, INV-4122.** The ledger shows INV-4122 (Quarry Lane, C014) as Paid, amount_paid 152.91 = full amount. A fresh 152.91 payment to it would overpay. Not applied (8.1); needs a person.
- **PAY-9041 — KESTREL EVENTS LTD, 640.00, ref "KESTREL 2211".** The payer is not in `customers.csv` and the reference is not an invoice number. Unmatched; needs a person (8.1), and Ben to contact the payer (8.2).
- **PAY-9042 — INV-9999, Little Fern, 212.40.** INV-9999 is not in the invoice ledger. Unreferenced; needs a person (8.1).

**STOP — stage 1 complete.** Handing `payments-matched.md` to the person. Stages 2 and 3 (age the debt, draft reminders) do **not** start until the matches are checked and the "Go on to stages 2 and 3" instruction is given (brief, Stages → STOP).
