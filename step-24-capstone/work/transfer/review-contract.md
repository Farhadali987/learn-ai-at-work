# Review Contract: AgriBench Survey Summary

**Committed before the run.** Run date: 2 November 2026. Source: `work/transfer/inputs/survey-responses.csv`.

## 1. What must be checked
The facts, figures and themes that make the summary usable:
- Every score average (ease_of_use, disease_accuracy, recommendation_usefulness, overall_satisfaction) recomputed from all 20 rows, to one decimal place.
- The total response count is exactly 20.
- Each of the three themes is backed by at least 3 distinct farmer_ids from the CSV.
- The quote for each theme appears verbatim in the comment field of the cited farmer_id.
- The sentiment split (positive/mixed/negative) counts match the overall_satisfaction column thresholds (≥4 / 3 / ≤2).
- No figure, theme or quote appears without a source reference (file + line number).
- Nothing is sent or published — the output is a draft only.

## 2. What evidence comes back
The output file (`work/transfer/output.md`) must include:
- **Control totals** at the top: number of rows read (20), sum of each score column, and the four averages.
- **Every theme row** carries its farmer_id count and the verbatim quote with its farmer_id.
- **Evidence table** at the end: for each figure, theme, and quote, the source file and line number (e.g., `survey-responses.csv line 4`). Anything that cannot be traced is marked "unverified."

## 3. What counts as success
- All four averages match a manual recompute to one decimal.
- All three themes have ≥3 supporting responses, and their quotes are verbatim from the CSV.
- The positive/mixed/negative counts sum to 20 and each individual count matches the threshold rule on overall_satisfaction.
- The evidence table traces every claim; no "unverified" items remain.
- The output is marked "DRAFT" and nothing is sent.

## 4. What stops the worker
It must stop and ask, not decide:
- If any row is missing or malformed (e.g., non-numeric score, missing farmer_id).
- If fewer than three themes reach the ≥3 response threshold.
- If a quote cannot be found verbatim in the CSV.
- If the sentiment split does not sum to 20.
- If any theme or quote would require inventing something not in the file.
- If the brief asks for something outside the envelope (e.g., send to farmers, modify the file).
