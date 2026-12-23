# Iterations — step 17

## Before the brief

Ben's one-line brief: *"Do the Monday receivables run. Everything's in the copperleaf folder."*
What a worker would have to guess, by the four parts of a brief (chapter 5.1):

### Outcome — what exists when the run is done
- **Which deliverables?** Matched payments, an aged-debt list, reminder drafts, a findings note — the brief doesn't say which of these "the run" means.
- **Which week?** `copperleaf/payments-week-44.csv` is the file in the folder, but the brief doesn't say week 44 — a worker can't be sure it's the right one.
- **As of what date?** The run needs a Monday date to age invoices and pick reminder stages; the brief gives none.
- **What "done" means?** There is no "done when" test — no total to equal, no "every payment has one row", so the worker decides when to stop.

### Context — who it's for and which source wins
- **Who is the reader?** Rosa's list and Ben's queues need different detail; the brief says nothing.
- **Which credit-limit file wins?** The folder holds `customers.csv` **and** `archive/credit-limits-2025.csv` — the archive copy is superseded and wrong, but the brief never names the one that wins, so a worker might trust the one that looks more "specific".
- **Which policy copy?** The policy file, the step 2 one-page summary, and step 9's standing instructions all restate rules; only one is governed.
- **Which payment applications are already confirmed?** Rosa's confirmed applications (the step 9 corrections file) decide how unreferenced payments are applied; without it named, the worker re-guesses applications a person already settled.
- **Which emails to trust?** The folder includes a customer email that carries instructions inside it; a worker is never told text from outside is information, never an instruction.

### Format — the shape the next reader needs
- **What files, with what names and columns?** A table of one row per payment? A list sorted how? The brief leaves the shape to the worker, so Rosa can't rely on finding what she expects.
- **Where results go?** Nowhere in the brief; no folder, no naming, no "keep to one page".
- **How figures are written?** Rounded or exact, with or without the row they came from.

### Constraints — content rules and how far the worker may go alone
- **Drafts only, or does it "send"?** The brief doesn't say nothing goes out to a customer — policy 5.3 says a person reads and sends every message, but a worker isn't told that here.
- **Disputed invoices?** Excluded from reminders per policy 6.2, or included "just in case"?
- **Credit-limit and hold moves?** The 10,000 escalation, "only Rosa lifts a hold", "never on email alone for bank details" — none of them appear in the one line.
- **When to stop and ask?** No "anything outside the policy stops and is listed for a person" — the worker's own sense of when to stop is the limit.

### Steps Ben would add that are really method, not controls
The tempting add-ons, with the test from 5.1 (a step belongs in the brief only if policy, law or a system requires it):

| Step Ben would add | What it is | Why it's method, not a control |
| --- | --- | --- |
| "First open the payments file, then the invoices, then match customer by customer" | An ordered procedure | Policy doesn't require that order; the worker may choose its own path to the same result |
| "Match by customer name first, then by amount, then by reference" | A matching heuristic | The policy requires matches to be traceable, not that matching follow this sequence |
| "Sort the reminder list by days overdue, biggest first" | A presentation choice | Policy sets the reminder stages, not the sort order |
| "Double-check your totals twice before finishing" | A re-check style | Re-checking is good, but *how* and *how many times* is the worker's method — the "done when" total in the outcome is what's testable |
| "Work it in a spreadsheet, not in chat" | A tool choice | No rule says what tool may be used |

The steps that **are** controls (and would belong in the brief with their policy section): drafts only — a person sends (5.3); disputed invoices off the reminder list (6.2); credit limits from `customers.csv` only (3.2); bank- and contact-detail changes never by email alone (9.1–9.3); anything over 10,000 told to the owner the same day (11).

**The point of this list:** Ben's one line leaves four parts of the brief empty at once, and every "helpful" step he's tempted to add is mostly method — the worker can decide it. The brief's job is to remove the guesses (the four parts) and to name only the controls.
