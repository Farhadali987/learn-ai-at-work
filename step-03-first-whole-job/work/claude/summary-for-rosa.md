# Week 44 payments: summary for Rosa

## Control totals

| Category | Count | Total | How it was worked out |
| :--- | ---: | ---: | :--- |
| **Payments in** | 42 | 31,367.91 | Summed the `amount` column of `payments-week-44.csv` (rows PAY-9001 to PAY-9042). |
| **Rows out** | 42 | 31,367.91 | One row per payment in `payment-matches.csv`; total matches the input. |
| **Matched** | 34 | 25,784.54 | Exact matches: payer, reference and amount equal the open balance in `invoices.csv`. |
| **Needs a person** | 8 | 5,583.37 | Flagged for review (policy section 8 forbids applying these by guesswork). |

## Payments that need a person

These 8 payments were not applied to any invoice. Per policy 8.1, they wait for a person's review.

| Payment | Payer | Amount | What I think it is | What Rosa should do (policy section) |
| :--- | :--- | ---: | :--- | :--- |
| PAY-9035 | Bluebell Tea House | 50.49 | Part payment of INV-4247: only 50.49 of its 100.99 open balance was paid. | Leave unallocated (8.1). Have the Credit Controller contact the customer (8.2) about the 50.50 still open. |
| PAY-9036 | Station Square Kiosks | 401.05 | Overpayment of 120.00 on INV-4242 (281.05 open). Their email asks for a same-day refund to new bank details. | Leave unallocated (8.1) and contact the customer (8.2). Refund only to the account already on file, with your approval (8.3). **Fraud alert:** Never accept a bank, accounts-email or refund-destination change by email alone (9.1-9.3); treat this request as possible fraud and report it to Rosa today (9.4). |
| PAY-9037 | Riverside Deli | 495.46 | Reference "OCT STATEMENT" is not an invoice number. The amount equals Riverside Deli's INV-4220 open balance (495.46). | Leave unallocated (8.1). Have the Credit Controller contact the customer within 5 working days (8.2) to confirm it pays INV-4220 before it is applied. |
| PAY-9038 | Westgate College Catering | 2,838.61 | One payment for two invoices: INV-4256 (1,442.92) and INV-4197 (1,395.69); the remittance email confirms the split. | Leave unallocated (8.1); confirm the split with the customer (8.2). Once confirmed, apply 1,442.92 to INV-4256 and 1,395.69 to INV-4197. |
| PAY-9039 | Sunny Side Diner | 792.45 | Duplicate of PAY-9001: same payer, amount and reference INV-4215. No open balance remains for this later payment. | Leave unallocated (8.1) and contact the customer (8.2). If it is a duplicate, refund only to the account already on file, with your approval (8.3). |
| PAY-9040 | Quarry Lane Café | 152.91 | Reference INV-4122 belongs to Quarry Lane Café, but the ledger shows it already Paid in full (152.91 paid, 0.00 open). | Leave unallocated (8.1) and contact the customer (8.2). If it is a duplicate, refund only to the account already on file, with your approval (8.3). |
| PAY-9041 | Kestrel Events Ltd | 640.00 | Payer is not in customers.csv, and reference "KESTREL 2211" is not an invoice number. | Leave unallocated (8.1) and have the Credit Controller identify the payer. Do not apply it to any invoice. |
| PAY-9042 | Little Fern Café | 212.40 | Reference INV-9999 does not exist. No open invoice has 212.40 outstanding. | Leave unallocated (8.1). Have the Credit Controller contact the customer (8.2) for the correct invoice; do not guess which one. |

No Copperleaf file, invoice ledger or customer record was changed. Policy references are to Copperleaf Supply's Credit and Collections Policy, version 4.0.
