# Thread: `match-payments` (step 15, instruction 8, job 1)

_Monday 2 November 2026. Reads `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv` (names). Draft only — nothing applied to the ledger, nothing sent._

## Result

**42 payments, 31,367.91 total (payment column re-added, two groupings).**
35 matched clean · 7 flagged.

### Matched clean (35)

Each is a single payment whose amount equals one open invoice, payer name matching the invoice's customer:

PAY-9020→INV-4240 · 9023→4227 · 9024→4239 · 9028→4264 · 9034→4181 · 9040→4122 · 9001→4215 · 9002→4258 · 9003→4216 · 9004→4255 · 9006→4260 · 9008→4252 · 9014→4243 · 9021→4257 · 9022→4200 · 9027→4187 · 9029→4244 · 9030→4254 · 9032→4228 · 9007→4235 · 9013→4210 · 9015→4232 · 9025→4236 · 9005→4259 · 9010→4226 · 9011→4248 · 9012→4253 · 9016→4118 · 9019→4246 · 9031→4230 · 9033→4267 · 9009→4241 · 9017→4229 · 9018→4249 · 9026→4263.

Note: PAY-9040→INV-4122 matches an invoice the ledger already shows **Paid** (amount_paid 152.91) — consistent, the payment that closed it, not an exception.

### Flagged (7) — for Rosa / Ben, none applied to the ledger

| Payment | Payer | Amount | Reference | Flag | Why |
| --- | --- | --- | --- | --- | --- |
| PAY-9035 | Bluebell Tea House (C016) | 50.49 | INV-4247 | **Partial** | INV-4247 is 100.99 open; this pays 50.49 of it — 50.50 still owed |
| PAY-9036 | Station Square Kiosks (C018) | 401.05 | INV-4242 | **Over** | INV-4242 is 281.05; over by **120.00** — sits in unallocated (8.1), refund only to the bank account on file with the Finance Manager (8.3) |
| PAY-9037 | Riverside Deli (C010) | 495.46 | OCT STATEMENT | **Unreferenced** | reference is not an invoice, but the amount equals open INV-4220 exactly; never applied by guesswork (8.1) — Ben confirms within 5 working days (8.2) |
| PAY-9038 | Westgate College Catering (C019) | 2,838.61 | INV-4256 INV-4197 | **Combined** | pays two invoices: 1,442.92 + 1,395.69 = 2,838.61 ✓; corroborated by the Westgate remittance email |
| PAY-9039 | Sunny Side Diner (C022) | 792.45 | INV-4215 | **Duplicate** | same payer, same amount, same invoice as PAY-9001 (both 792.45 → INV-4215) |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | **Unreferenced, unknown payer** | no such customer in `customers.csv`, no such invoice; to unallocated (8.1) |
| PAY-9042 | Little Fern Café (C002) | 212.40 | INV-9999 | **Unreferenced** | INV-9999 is not in the invoice file; to unallocated (8.1), Ben confirms (8.2) |

### How I checked it (so you can, too)

- **Re-add the total:** payment column = 31,367.91, re-added in two groupings (rows 1–21, then 22–42; both meet at the same running total).
- **Row count:** 42 payments = 35 matched + 7 flagged, no payment left unaccounted.
- **Open a flagged payment:** PAY-9036 against INV-4242 (401.05 vs 281.05 → 120.00 over), and PAY-9038 against the two Westgate invoices (they add exactly to the payment).

_Draft only. No ledger changed, nothing sent. Waiting for your review before `refresh-figures` starts._
