# Four-Part Brief: AgriBench Survey Summary

## Outcome
Turn 20 made-up farmer survey responses about AgriBench Global's AI crop disease identification service into a one-page summary of the top three themes, with a farmer quote for each theme, plus the overall score averages and a count of positive/negative/mixed responses.

## Context
- `work/transfer/inputs/survey-responses.csv` — the only source of farmer feedback and scores. 20 rows, columns: farmer_id, crop_type, region, ease_of_use, disease_accuracy, recommendation_usefulness, overall_satisfaction, comment.
- No other file, memory or outside knowledge may be used. All figures and quotes must come from this file.
- The service is AgriBench Global's AI-powered crop disease identification app for farmers in Sindh, Pakistan.

## Format
A single Markdown file saved as `work/transfer/output.md`, with these sections:
1. **Header** — title, date (2 November 2026), source file name.
2. **Score summary** — average of each of the four score columns (1–5), rounded to one decimal, plus the number of responses (20).
3. **Top three themes** — three themes, each with a 1–2 sentence description, a count of how many responses mention it, and one verbatim quote from a farmer (with farmer_id).
4. **Sentiment split** — count of positive (overall_satisfaction ≥ 4), mixed (3), and negative (≤ 2) responses.
5. **Evidence table** — every figure, theme, and quote traced to its source (file + line number). Anything that cannot be traced is marked "unverified."

## Constraints
- Draft only. Send nothing. No email, no message, no post.
- Quote farmers' comments exactly as written in the CSV. Do not paraphrase a quote.
- Do not invent themes, scores, or quotes. Every claim must trace to a row in the CSV.
- If a theme cannot be traced to at least 3 responses, do not include it.
- Do not include farmer names or contact details (there are none in the file; use farmer_id only).
