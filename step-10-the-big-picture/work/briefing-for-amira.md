# Briefing for Amira: where AI work is going, and where Copperleaf stands

*One page, in plain words. Everything about a specific product is dated at the bottom,
because those facts change monthly. The ideas (the ladder, the horizons) are not dated;
the products are.*

## What is changing

The same text box now leads to very different machines. The book calls this a **ladder**:
you start by *asking* a question, then you *hand over a task*, and at the top you *set the
limits and review a standing job*. Each rung up does more of the work on its own, and needs
more control. Across the wider change there are **five horizons**, from a single AI helper
to whole companies — and most firms are on the first horizon today. The book puts it in one
line: the five horizons are *"the steps in that change, from the AI Agent era to a possible
autonomous economy."*

## Where Copperleaf is today

Copperleaf's work now sits on the **task rung**: we hand Claude whole jobs — a week's
figures, an overnight pack of reminders — and we check each one before we keep it. We have
already drawn what the **role rung** looks like: a standing month-end job whose rules, limits
and corrections are written down, with a named person (Rosa) who checks it and signs it. In
one line: we have moved from *I ask, it answers* to *I set the limits, it works, I review*.

## What the next rung would ask of Copperleaf

To go up a rung, a job needs four things, and each is a piece of work, not a hope:

- **A written briefing** — the job, its inputs, and what "done" looks like, so anyone (or any
  future run) can pick it up.
- **Limits in writing** — what the worker may and may not do: no sending to a customer, no
  applying a payment by guesswork, no writing its own corrections.
- **Checking** — check the result against the files, and get a second opinion on anything a
  customer will read.
- **An accountable person** — someone who owns it, checks it and signs, and answers if it is
  wrong. That is Rosa for the receivables work.

Steps 17 to 23 of this bootcamp build exactly these four, one at a time.

## Claims with a date

| # | Claim about a product | Date | Source (link) | The exact line it relies on |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Claude's "new projects" (a conversation with a coordinator that starts threads) are a beta, rolling out in stages. | since 17 September 2026 | [Anthropic — "Projects are becoming a conversation with Claude"](https://claude.com/resources/articles/projects-redesigned) | "They are a beta, rolling out in stages since 17 September 2026." |
| 2 | Who has the new projects: Pro/Max/Ultra are rolling out; Free gets classic projects only (up to five). | as checked 11 December 2026 | [Anthropic — "What are projects?"](https://support.claude.com/en/articles/9517075-what-are-projects) | "Pro, Max and Ultra: the new projects are rolling out… Free: classic projects only (up to five)." |
| 3 | Skills are added under **Settings → Plugins**, and Claude can make files with **Code execution and file creation** on. | current app | [Anthropic — "Use skills in Claude"](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | "You will find your skills under Settings → Plugins later in the bootcamp, when you write your first one." |

*Any claim about a product's features, price or plan that is not in this table should be
removed, or dated and linked the same way, before this page goes to Amira.*

---

## Sources for Copperleaf today

Each thing the page says Copperleaf does now, and the step and file of this bootcamp that shows it:

| The page says Copperleaf does this now | Shown by (step · file) |
| :--- | :--- |
| Hands Claude a whole job and reads its answer (the query rung) | Step 03 · `step-03-first-whole-job/` |
| Hands Claude whole jobs and checks each deliverable before keeping it (the task rung) | Step 04 · `step-04-three-deliverables/work/claude/figures.csv` |
| Gets a second opinion on anything a customer will read | Step 06 · `step-06-second-opinion/` |
| Runs an overnight job from a written brief, then a person checks it in the morning | Step 07 · `step-07-overnight-client-job/work/brief.md` |
| One shared worker, one rule that closes every send path, a skill approved by name (the role rung's control) | Step 08 · `step-08-shared-worker/work/who-can-send.md` and `work/skill-approval.md` |
| A standing month-end job: written instructions, a skill, a script and a corrections file a person adds to | Step 09 · `step-09-month-end-setup/work/month-end/build_report.py` and `work/month-end/instructions.md` |

*Steps 3 to 9 are what the page's "Where Copperleaf is today" is based on; the next rung's
four pieces are the work of Steps 17 to 23.*
