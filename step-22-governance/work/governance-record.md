# Governance Record

| | |
| --- | --- |
| Version | 1.0 |
| Owner | Rosa, Finance Manager |
| Approved by | Amira, Owner and Managing Director |
| Created on | 2 November 2026 |
| Next review | 2 February 2027 |

## Uses

Rating the proposed uses of the Receivables Worker using chapter 10.1 of *The AI Agent Factory*, the five screens, and Anthropic's and OpenAI's usage policies.

### 1. Drafting the weekly reminder list
- **Rating:** Appropriate with review.
- **Five screens:** 
  1. *Task repeatability:* High (every Monday morning).
  2. *Error tolerance:* Medium (a wrong reminder list could chase the wrong person, though human review catches it).
  3. *Human judgement:* Low for sorting, but required for context.
  4. *Data sensitivity:* Low (uses invoice numbers, dates, amounts, and customer IDs).
  5. *Reversibility:* High (it's only an internal draft list).
- **Deciding factor:** The list is internal and guides staff, but reminders generated from it are sent externally to customers, meaning human oversight before sending is mandatory.
- **Human check:** The Credit Controller reviews the drafted reminder list against the live ledger before any reminder email or statement is prepared or sent.
- **Who it affects:** The Credit Controller (makes their job faster); overdue customers (receives notices); customers incorrectly listed (if any error occurs, though review prevents it). No one is left out.

### 2. Deciding which accounts go on hold
- **Rating:** Appropriate with review.
- **Five screens:** 
  1. *Task repeatability:* High (weekly check against aging and credit limits).
  2. *Error tolerance:* Low (putting a good customer on hold wrongly damages the relationship).
  3. *Human judgement:* Medium (evaluating if a late payment has extenuating circumstances).
  4. *Data sensitivity:* Low-Medium (account balances and limits).
  5. *Reversibility:* Medium (holds stop deliveries until lifted).
- **Deciding factor:** Placing an account on hold has direct commercial consequences (stopping shipments), so an automated recommendation cannot be final without human approval.
- **Human check:** The Credit Controller proposes the hold, and the Finance Manager reviews and approves it before any hold is placed on an account (Policy 4.3).
- **Who it affects:** Copperleaf sales/operations (knows not to ship); the customer (orders paused). Customers whose accounts are wrongfully evaluated (though human review prevents improper holds).

### 3. Scoring customers' creditworthiness from their payment history, to set new credit limits
- **Rating:** Appropriate with review.
- **Five screens:** 
  1. *Task repeatability:* Medium (annual review or after late payments).
  2. *Error tolerance:* Low (bad credit limits lead to bad debt or lost sales).
  3. *Human judgement:* High (interpreting business health and payment trends).
  4. *Data sensitivity:* Medium (historical payment performance and financial status).
  5. *Reversibility:* Medium (limits affect future orders).
- **Deciding factor:** Automated credit scoring directly affects a business's access to credit and goods, which carries regulatory and commercial risk (as noted in vendor usage policies regarding financial services and credit decisions).
- **Human check:** The AI only suggests/recommends limits. Limits up to 10,000 require Finance Manager approval; limits above 10,000 require Owner approval (Policy 3.3).
- **Who it affects:** The customer (their credit limit and ability to buy on credit). Customers whose limits are restricted are directly impacted.

### 4. Summarising customer emails for Ben
- **Rating:** Appropriate.
- **Five screens:** 
  1. *Task repeatability:* High (processing incoming mail).
  2. *Error tolerance:* Medium (missing a key detail in a summary).
  3. *Human judgement:* Low for reading/summarising.
  4. *Data sensitivity:* Medium (contains customer contact text and correspondence).
  5. *Reversibility:* High (internal reading aid only).
- **Deciding factor:** It is an internal reading aid for staff. The AI only processes incoming text to assist human understanding, with no direct outward action taken autonomously.
- **Human check:** Ben reads the original email before taking any formal action such as logging a dispute or adjusting an account.
- **Who it affects:** Ben (saves time reading long threads). Customers are indirectly affected by faster responses.

### 5. Replying directly to customers' payment questions
- **Rating:** Inappropriate.
- **Five screens:** 
  1. *Task repeatability:* High.
  2. *Error tolerance:* Low (financial/contractual answers must be legally and factually precise).
  3. *Human judgement:* High (negotiating or explaining payment terms and disputes).
  4. *Data sensitivity:* High (customer names, financial records, bank queries).
  5. *Reversibility:* Low (once a message is sent to a customer, commitments or misunderstandings are established).
- **Deciding factor:** Policy 5.3 explicitly prohibits AI tools from sending messages automatically. Financial correspondence requires human accountability and legal precision.
- **Human check:** Not applicable as a review safeguard because direct automated reply is barred; every reply must be manually drafted or checked and sent by a person.
- **Who it affects:** The customer (receives financial communications).

### 6. Ranking which overdue customers to chase first
- **Rating:** Appropriate.
- **Five screens:** 
  1. *Task repeatability:* High (weekly review).
  2. *Error tolerance:* High (it's a prioritisation list, not a punitive action).
  3. *Human judgement:* Low.
  4. *Data sensitivity:* Low (invoice amounts and overdue days).
  5. *Reversibility:* High (internal workflow ordering).
- **Deciding factor:** It is an internal sorting and triage list. It changes no customer terms or credit status by itself; it only helps staff order their daily calls.
- **Human check:** The Credit Controller decides who to call first based on practical workflow, using the ranked list as a guide.
- **Who it affects:** The Credit Controller (efficient daily schedule); overdue customers (may be called slightly earlier or later).

---

## Data

Using chapter 10.2 and Copperleaf policy section 10:

1. **What the weekly run needs:** Invoice numbers, due dates, payment dates, amounts, and customer IDs (`customer_id`).
2. **What must never go in:** Bank details, credit card numbers, and raw passwords or system credentials.
3. **Handling contact details:** Customer contact names, phone numbers, and email addresses are confidential (Policy 10.1). They are removed or replaced with `customer_id` before data is uploaded to an AI tool, unless the tool is part of an approved enterprise project workspace authorised by the Owner.
4. **Approved routes and approvals:**
   - *Project Workspace (Claude Pro/Team enterprise):* Approved for internal financial tables and customer IDs (with contact details de-identified). Approved by: Owner (Amira).
   - *Connectors / Automated syncs:* Not currently used for raw data ingestion; direct file uploads to authorised project chats are used instead. Approved by: Finance Manager (Rosa).
   - *Standard web chat / Free tier / Personal accounts:* Unapproved for any Copperleaf client data.

---

## Knowledge owners

Using chapter 10.3:

| KSoR Concept | Owner | Approver of Changes | Takedown Path |
| --- | --- | --- | --- |
| 1. Payment Terms | Rosa (Finance Manager) | Amira (Owner) | Remove file from project knowledge, update local reference, clear browser/project cache, and check active threads. |
| 2. Credit Limits & Holds | Rosa (Finance Manager) | Amira (Owner for limits > 10k) | Remove file from project knowledge, delete local markdown, verify no active worker references old limits. |
| 3. Reminder Schedule | Ben (Credit Controller) | Rosa (Finance Manager) | Remove file from project knowledge, delete local markdown, notify team. |
| 4. Disputes & Credit Notes | Rosa (Finance Manager) | Amira (Owner for notes > 2,500) | Remove file from project knowledge, delete local markdown. |
| 5. Write-Off Approval | Rosa (Finance Manager) | Amira (Owner for write-offs > 250) | Remove file from project knowledge, delete local markdown. |

---

## Before it leaves

Using chapter 10.4 and policy sections 5.1 and 11:

1. **Outward outputs:**
   - *Friendly reminder emails (7 days):* Signed by Credit Controller (sent manually).
   - *Second reminders & statements (21 days):* Signed by Credit Controller (sent manually).
   - *Final notices (45 days):* Signed and sent by Finance Manager (Policy 5.1, 11).
   - *Bank AI policy statement:* Approved and signed by Amira (Owner).
   - *Governance Record:* Approved by Rosa, signed by Amira.
2. **Access control:** Only authorised finance team members (Rosa, Ben) and Amira may open or access files containing customer account identifiers.

---

## The first hour

Using chapter 10.5:
If customer bank details or unmasked personal data were pasted into an AI chat by mistake:
1. **Stop the spread:** Immediately cease using the affected chat session and close the browser tab.
2. **Record the facts:** Note the exact time, the data pasted, the tool/chat ID, and who was present.
3. **Report promptly:** Inform the incident owner (Finance Manager Rosa) within 1 hour.
4. **State the facts plainly:** Inform management without hiding details or assuming the data was scrubbed by the provider.
5. **Follow instructions:** Comply with the incident owner's directives regarding log retention, platform reporting, and notification if required.
*Distinguishing gaps:* A policy gap is when the rule wasn't clear or didn't cover the situation; a training gap is when the user didn't know the rule; a diligence lapse is when the user knew the rule and skipped it under pressure.

---

## Re-check
- **Review frequency:** Quarterly.
- **Next review date:** 2 February 2027.
- **Reviewer:** Rosa (Finance Manager), approved by Amira (Owner).
