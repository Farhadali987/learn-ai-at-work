# Role Contract Test — Copperleaf Receivables Worker

_Tested against the four checks for a first draft in chapter 2.6 of The AI Agent Factory._

## The Four Checks

| # | Check | Pass/Fail | Quoted line / Evidence |
| :--- | :--- | :--- | :--- |
| 1 | **Complete fields** | **PASS** | Every heading and field has an entry or a placeholder: "Change log: _(empty)_", "Open questions", and "Runtime needs: see `work/feature-choices.md`". |
| 2 | **Owner as individual** | **PASS** | "- **Accountable owner:** Rosa, Finance Manager — she approves the worker's knowledge and signs off its work before it is used." |
| 3 | **Authority verbs** | **PASS** | The "What bounds it" table uses specific verbs for every action: "observe", "execute (internal)", "draft", "never", "recommend", "escalate". |
| 4 | **Vendor/model isolation** | **FAIL** | "Claude project" appears in headings outside Runtime needs: "- **Tools it runs in:** the Claude project with the bootcamp folder linked" and "- **Surface:** the Claude project on Rosa's machine". To pass, these should be generic (e.g., "AI project with folder access"). |

## Portability Question

**Could someone else run this worker on another vendor's app using only this page?**

**Mostly yes.** The Role Contract defines the mission, responsibilities, knowledge sources, and authority boundaries clearly enough that it could be moved to ChatGPT, Gemini, or a custom agent framework.

However, the specific mentions of a "**Claude project**" and "**scheduled tasks**" (a specific Claude feature) in the tools and surface sections make it slightly tied to the current vendor. If these were described by their *capability* (e.g., "a workspace with file access and the ability to run tasks on a schedule") instead of their name in Claude, the portability would be 100%. The "Runtime needs" section correctly isolates the model-specific choices (Sonnet 5.5) as the book requires.

## Result

**Draft 1 is a strong start but requires one change to pass Check 4.** The vendor name "Claude" should be removed from the "What it works with" and "How it runs and is reached" sections to ensure the contract is truly portable and owned by Copperleaf, not the vendor.
