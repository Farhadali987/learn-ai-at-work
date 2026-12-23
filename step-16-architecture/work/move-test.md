# Move Test — what Copperleaf keeps, loses, and re-builds (step 16)

_Chapter 4.6's test: if tomorrow the Receivables Worker moved from the Claude app to the other vendor's app, what would Copperleaf keep because it owns it, what would it lose, and what would it have to set up again? Then chapter 4.10's question: what changes when Ben and Rosa, not only the learner, use the worker?_

**The rule 4.6 is really asking:** the top layers (channels, the runtime/model) are **rented** — they belong to the app and change without warning. Everything a company wants to still have after a move must live in the **owned layers below** — files it writes and versions itself. So the test is: *after a wipe of the app, does tomorrow's work still come out correct from the files alone?*

---

## 1. What Copperleaf KEEPs — every "keep" is a file in the repo

These are the owned records. All paths verified present in this repo.

| Keep | Path | Why it survives the move |
| --- | --- | --- |
| The one rule that wins (KSoR) | `copperleaf/policies/credit-and-collections-policy.md` | Owned, versioned, has owner + approval date. Any vendor reads it the same way. |
| Who the customers are, their credit limits | `copperleaf/customers.csv` | A file, not an app feature. |
| The invoice ledger and statuses | `copperleaf/invoices.csv` | Owned. |
| The week's raw payments | `copperleaf/payments-week-44.csv` | Owned. |
| Dispute and remittance evidence | `copperleaf/emails/02-brickyard-dispute.md` (and `01`, `03`, `04`) | The story of a matter lives in these owned files, not in the model's memory of a chat. |
| Rosa's confirmed payment applications (SSoR-in-embryo) | `step-09-month-end-setup/work/month-end/corrections.csv` | A log Copperleaf writes, so it carries over. |
| The checked figures / age bands | `step-04-three-deliverables/work/claude/figures.csv` | Owned working result. |
| The one-page rule snapshot | `step-02-markdown/work/credit-policy-summary.md` | A copy Copperleaf made (still a copy — the policy above is the one that wins). |
| The Role Contract and its carried copies (the bounds table) | `step-14-role-contract/work/role-contract.md` → `step-15-operating-rhythm/work/role-contract.md` → `step-16-architecture/work/role-contract.md` | The "what it may and may not do" rule-set travels as text. |
| Step 15's split-run state notes | `step-15-operating-rhythm/work/split-run/match-payments.md` and `triage-emails.md` | Owned state. |
| The superseded sheet we must NOT apply | `copperleaf/archive/credit-limits-2025.csv` | Even the *trap* is a file we own — so a vendor swap can't silently resurrect the old 45-day terms, because the archive copy sits here, struck out by Appendix A. |

**The point:** every keep is a path in this repo. None depends on the app. A new vendor opens the same folder and has the same rules, same case state, same evidence.

---

## 2. What Copperleaf LOSES (rented, so it does not travel)

These belong to the current app's account or project; a new vendor starts empty on all of them.

- **The app's own memory** — anything the Claude project had pinned in its memory settings (e.g. "never commit or push", "keep the contract to one page"). A new vendor's memory store is empty. _This is the wipe test in action: nothing authoritative is lost, because none of these rules actually live in memory — they live in the policy and the role contract above._
- **The app-specific coordinator / threads and the chat history of the runs** — the *transcript* of what was said is a rented feature. What it produced (the `work/` files) is kept; the conversation itself is not.
- **The cloud project's scheduled tasks** — the overnight/daily runs set up in step 7 are Claude's feature. They have to be recreated on the new vendor (or on a different trigger), or the "runs while the computer is off" capability simply isn't there.
- **The model itself** — the runtime is rented (4.6). The new vendor uses its own model; the quality and behaviour of a run can differ, so the checks ("every figure traced, a person re-adds the totals") matter more, not less, on a new model.

---

## 3. What Copperleaf has to SET UP AGAIN

- A new project on the new vendor's app, with this repo's folder linked.
- The standing instructions re-entered (the "never commit or push", "keep the contract to one page", the read-only rules) — as project instructions, not app memory, so they survive the *next* move too.
- A replacement for the scheduled-task runs, in whatever trigger the new vendor offers.
- A re-run of the checks, because the new model may answer differently — owned records don't change, but the rented brain does.

**Cost of the move, in one line:** some setup work (re-link, re-enter instructions, re-create triggers) and a re-check pass. It does **not** lose its rules, its case files or its evidence, because all of those are owned files. That is the answer to the accountant's question.

---

## 4. Chapter 4.10 — what changes when Ben and Rosa use the worker, not only me

Today the worker runs under the learner's login and the learner's project; the people it serves (Rosa, Ben, Amira) only read what it leaves in `work/` and act on it. When Ben and Rosa themselves start *asking* the worker for things, three things change (4.10):

1. **Who can ask changes, not who it works for.** The worker still serves Copperleaf; it just answers more people. Adding a channel to Ben must **not** grow the worker's authority — it may still only draft, never send, never change a record (the "never" rows in the role contract don't loosen because a manager can now type into the chat).
2. **A worker doing a business process needs its own identity**, not one person's personal login, so it keeps running if that person leaves or is reassigned.
3. **A "rows on who may ask for what" list is needed** — each named person gets their own scope of requests, and a second-person / owner check stays on anything high-value, exactly as the role contract's bounds table already requires.

The owned records from section 1 are what make this safe to hand to more people: because the rules and the case state are in versioned files, two or three users don't fork the knowledge apart the way three separate chats would.
