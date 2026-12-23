# De-Identification Check

| | |
| --- | --- |
| Date | 2 November 2026 |
| Prepared by | Finance Team |
| Source file | `copperleaf/customers.csv` |
| Output file | `work/de-identified/customers-for-analysis.csv` |

## What was removed and why
In accordance with Copperleaf Policy section 10.2 ("Bank details are never uploaded to an AI tool. Contact names are removed or replaced with the customer's account number before data is shared with an AI tool"):
- **`name` (Customer business name):** Removed to prevent exposing full business trading identities where unnecessary for general segment analysis.
- **`contact_role`:** Removed as it contains person-specific metadata.
- **`contact_email`:** Removed as email addresses constitute direct personal and contact data that must never be uploaded to external AI tools unless specifically approved by the Owner.

## What was kept
- **`customer_id` (`C001`, `C002`, etc.):** Kept so that records remain distinct and linkable to internal financial ledgers without exposing personal or business names.
- **`type` (Café, Restaurant, Hotel, etc.):** Kept to enable categorical and sectoral payment behaviour analysis.
- **`credit_limit`:** Kept to analyse credit tier correlations with payment performance.
- **`payment_terms_days`:** Kept to verify adherence to standard 30-day terms.
- **`account_status`:** Kept to account for active/under review standings in analysis.

## Can the analysis still be done?
Yes. Payment behaviour, credit limits, account status, and business types can be fully analysed and grouped by `customer_id` and category type without needing company names, contact names, or email addresses.
