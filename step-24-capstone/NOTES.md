# Step 24: Notes

## 1. Transfer challenge: what carried over, what I adapted, and one check that caught something

_(my words)_

The method of reading, sorting, identifying themes, tracing evidence, and checking results carried over unchanged from the previous challenge. I adapted the method by applying it to agricultural AI customer feedback instead of the original survey field. One important check caught incorrect sentiment classifications: F003 and F006 were incorrectly marked Positive instead of Negative, and F018 was incorrectly marked Positive instead of Mixed. Correcting these errors gave us the verified counts: 10 Positive, 4 Mixed, and 6 Negative.

## 2. How Claude shows a run's record (and ChatGPT, if I used it)

_(my words)_

Claude shows the run record through its conversation history, including prompts, responses, decisions, and generated files. ChatGPT also maintains conversation history where questions, answers, corrections, and outputs can be reviewed. For reliable verification and reproducibility, important decisions and final outputs should be saved in the project repository.

## 3. The prompts I wrote myself for this step

_(my words)_

I wrote prompts to define the AgriBench Global survey, generate 20 realistic farmer responses, establish the AI Worker's Authority Envelope, analyze feedback, identify the top three themes, and verify the evidence.

I also wrote prompts to correct sentiment classifications and verify the final counts.

If I could rewrite one prompt, I would make the evidence-verification instructions more specific from the beginning. I would require the AI Worker to check every farmer ID, satisfaction score, sentiment classification, theme, and quote against the original survey data before producing the final report. This would help prevent incorrect classifications and reduce rework.

## 4. Check yourself scores, and what I'll re-read for any under 70 percent

| Domain | Score | Re-read if under 70% |
|--------|-------|----------------------|
| AI Fluency | 80% | — |
| Prompt Engineering | 80% | — |
| AI Agents and AI Workers | 85% | — |
| Skills and Connectors | 75% | — |
| Governance and Risk Management | 75% | — |
| Evaluation and Benchmarking | 85% | — |

All domains are currently above 70%. I will re-read the relevant course sections and practice more questions in any domain where my understanding is below 70% in a future assessment.

## 5. Route and hours

Route: Full Route

Hours — in class: 40 · at home: 60 · total: 100

I plan to complete the full learning path, including theoretical lessons, practical exercises, AI Agent development, AI Worker implementation, evaluation, governance, and the final capstone project.

## 6. What I learned

_(my words)_

In this capstone step, I learned how to design an AI Worker for a real-world knowledge-work task. I learned how to define its responsibilities, create an Authority Envelope, generate and analyze synthetic survey data, identify meaningful themes, and verify every finding against source evidence.

I also learned that AI-generated results must be checked by humans. Incorrect sentiment classifications showed me why evidence tracing, accurate counts, human approval, and clear DRAFT labels are important for building reliable AI Workers.

## 7. What was hard, and how I got past it

_(my words)_

The hardest part was verifying the AI-generated survey results and finding incorrect sentiment classifications. Some farmer responses were assigned the wrong sentiment, which affected the final counts.

I got past this by checking each farmer's satisfaction score against the original survey data, correcting the classifications, and verifying the evidence table again. I learned that AI-generated results should never be trusted without proper evidence and human review.

## 8. What I'll learn next on my own

_(my words)_

I will continue learning how to design, build, and deploy reliable AI Agents and AI Workers. My next focus will be Python, API integration, agent orchestration, database management, evaluation frameworks, and human-in-the-loop systems.

I also want to improve my prompt engineering, AI governance, security, and benchmarking skills so I can build practical, trustworthy AI solutions for real-world problems through AgriBench Global.
