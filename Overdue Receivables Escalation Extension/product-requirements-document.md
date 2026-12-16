# Product Requirements Document (PRD)

**Title:** AR Collections Prioritization Agent Extension
**Date:** 2026-12-15
**Owner:** Finance / Accounts Receivable Product Team
**Solution Category:** Agent Extension

---

## Product Purpose & Value Proposition

**Elevator Pitch:**
AR and collections teams spend significant time manually triaging overdue accounts. The existing SAP Receivables Payables Clearing Agent automates clearing but provides no intelligent prioritization. This extension adds automatic overdue flagging, high-value threshold classification, and an inline executive collections summary — giving specialists immediate focus and managers instant portfolio visibility.

**Business Need:**
Collections specialists have no automated way to surface which customers are overdue and which represent the highest financial risk. This results in inconsistent prioritization, missed follow-ups on high-value accounts, and time-consuming manual analysis across spreadsheets and S/4HANA reports. The base clearing agent does not address this gap.

**Expected Value:**
- Reduce average collections cycle from 45 to 30 days
- Reduce overdue AR balances exceeding 30 days by 20% within 3 months
- Cut manual collections triage time by 80%

**Product Objectives (Prioritized):**
1. Automatically identify and flag overdue customer receivables exceeding 30 days when the agent is queried
2. Classify and prioritize accounts with balances above €10,000 for immediate collections follow-up
3. Deliver a structured executive collections summary inline in the agent's conversational response

---

## Business Metrics

| Metric | Baseline | Target | Timeline | Process / Capability | Source |
|--------|----------|--------|----------|----------------------|--------|
| Average collections cycle | 45 days | 30 days | — | Invoice to Cash / Collections Management | user |
| Overdue AR balances >30 days | — | Reduce by 20% | 3 months | Process Accounts Receivable / Open Item Management | user |
| Manual collections triage time | — | Reduce by 80% | — | Collections Management / AR Prioritization | user |

---

## User Profiles & Personas

### Primary Persona: Maria — AR Specialist

Maria is a 34-year-old Accounts Receivable specialist at a mid-sized manufacturing company. She manages a portfolio of 200+ customer accounts and starts each day by reviewing open items in SAP S/4HANA. She spends 2–3 hours each morning manually filtering overdue items, identifying high-risk customers, and noting which accounts need follow-up calls. She is comfortable with SAP and ERP systems but frustrated by the lack of intelligent filtering — she often misses high-value accounts buried in long open item lists. Her success metric is keeping the overdue rate below target and reducing the time it takes to close open items.

### Secondary Persona: Lucas — Collections Manager

Lucas is a 42-year-old Collections Manager responsible for a team of 6 AR specialists. He needs a daily picture of the collections portfolio to direct team effort and report to the CFO. Currently, he compiles a weekly summary manually from individual team reports and S/4HANA extracts. He values conciseness and accuracy — a clear view of total exposure, top debtors, and aging distribution is exactly what he needs. He is not a heavy system user himself but relies on the agent for quick answers during leadership reviews.

### Other User Types

- **Billing Specialists**: Manage invoice issuance and need to quickly identify disputed or high-risk accounts that may be feeding into overdue balances.
- **Finance Controllers / CFO**: Consumers of the executive summary output — need aggregate overdue figures and trend visibility without accessing SAP directly.

---

## User Goals & Tasks

### For Maria (AR Specialist):

**Goals:**
- Identify all overdue customer accounts exceeding 30 days without manual filtering
- Focus daily collections effort on the highest-value and highest-risk accounts first

**Key Tasks:**
- Query the agent for the current overdue receivables list, prioritized by value
- Review high-priority accounts (>€10,000) flagged for immediate action
- Use credit management data surfaced by the agent to assess risk before initiating contact

### For Lucas (Collections Manager):

**Goals:**
- Get an instant, accurate view of the collections portfolio to direct team effort and report upward

**Key Tasks:**
- Request the executive collections summary from the agent
- Review top 5 debtors, aging buckets, and total overdue exposure
- Share summary output with finance leadership

---

## Product Principles

1. **Prioritization over enumeration**: Surface the accounts that matter most, not every open item. Ordering by risk and value is core to the experience.
2. **Inline visibility**: All key information — prioritized list, executive summary — is delivered within the conversational agent response. No additional report or dashboard access required.
3. **Threshold transparency**: The flagging and classification rules (30 days, €10,000) are explicit and consistent. Users understand why an account is flagged.
4. **Non-invasive extension**: The base agent is not modified. The extension augments behavior declaratively and can be independently deployed or removed.

---

## Business Context

**Current State:**
AR specialists use SAP S/4HANA for open item management but rely on manual extraction and spreadsheet analysis to identify overdue accounts and prioritize collections. The Receivables Payables Clearing Agent automates document clearing but does not perform collections prioritization or generate portfolio summaries.

**Strategic Alignment:**
This extension supports the finance organization's goal of improving working capital management, reducing DSO (Days Sales Outstanding), and enabling data-driven collections operations aligned with the Invoice to Cash E2E process.

---

## Goals and Non-Goals

### Goals (In Scope)

- Automatically flag customer receivables overdue more than 30 days when queried via the agent
- Classify accounts with open balances exceeding €10,000 and overdue more than 30 days as high-priority
- Generate an executive collections summary: total overdue amount, flagged customer count, top 5 debtors by balance, and aging buckets (31–60, 61–90, 90+ days)
- Surface credit management data for high-priority accounts
- Provide dispute visibility for flagged accounts

### Non-Goals (Out of Scope)

- Automated outbound collections communication (emails, calls, dunning letters)
- Automated payment processing or posting
- Modification of the base Receivables Payables Clearing Agent source code
- External BI dashboard or reporting outside the agent conversational response
- Real-time streaming of AR data; the extension queries on demand

---

## Requirements

### Must-Have Requirements

**REQ-01**: Overdue Receivables Flagging

- **Problem to Solve**: Specialists cannot instantly see which customer accounts are overdue without manual filtering in S/4HANA.
- **User Story**: As an AR specialist, I need the agent to automatically identify and list all customer receivables overdue more than 30 days so that I can begin collections work without manual triage.
- **Acceptance Criteria**:
  - Given a user queries the agent for overdue receivables, when the agent responds, then it lists all open items overdue > 30 days grouped by customer.
  - Given an overdue item is identified, when it is included in the response, then the overdue age in days is shown.
- **Maps to Objective**: Objective 1
- **Priority Rank**: 1

**REQ-02**: High-Value Collections Prioritization

- **Problem to Solve**: High-value overdue accounts (>€10,000) are not distinguished from low-value ones, causing misallocation of collections effort.
- **User Story**: As an AR specialist, I need overdue accounts exceeding €10,000 to be clearly marked as high-priority so that I can direct my effort to the accounts with the greatest financial impact first.
- **Acceptance Criteria**:
  - Given the agent has identified overdue receivables, when any customer's total overdue balance exceeds €10,000, then that account is marked as HIGH PRIORITY in the response.
  - Given a HIGH PRIORITY account is returned, when displayed, then it appears at the top of the list ordered by overdue balance descending.
- **Maps to Objective**: Objective 2
- **Priority Rank**: 2

**REQ-03**: Executive Collections Summary

- **Problem to Solve**: Collections managers have no instant view of portfolio-level overdue exposure without compiling reports manually.
- **User Story**: As a collections manager, I need the agent to generate a structured executive summary of the current collections portfolio so that I can report portfolio status to leadership and direct team effort without manual compilation.
- **Acceptance Criteria**:
  - Given a user requests a collections summary, when the agent responds, then the summary includes: total overdue amount, number of flagged customers, top 5 debtors by overdue balance with their amounts, and aging bucket breakdown (31–60 days, 61–90 days, 90+ days).
  - Given the summary is returned, when displayed, then it is formatted in a structured, scannable layout within the conversational response.
- **Maps to Objective**: Objective 3
- **Priority Rank**: 3

**REQ-04**: Credit Management Data for High-Priority Accounts

- **Problem to Solve**: AR specialists lack credit risk context when deciding how urgently to pursue a high-value overdue account.
- **User Story**: As an AR specialist, I need credit management information for high-priority accounts surfaced alongside the overdue data so that I can assess risk before initiating collections contact.
- **Acceptance Criteria**:
  - Given a high-priority account is flagged (>€10,000, >30 days), when the agent returns that account's details, then credit limit, credit exposure, and risk category are included if available via the Credit Management API.
- **Maps to Objective**: Objective 2
- **Priority Rank**: 4

**REQ-05**: Dispute Visibility for Flagged Accounts

- **Problem to Solve**: Collections specialists may contact a customer about an amount that is under dispute, causing friction and wasted effort.
- **User Story**: As a billing specialist, I need to see any open disputes for flagged accounts so that I can exclude disputed amounts from collections actions.
- **Acceptance Criteria**:
  - Given an overdue account is flagged, when the agent returns that account's details, then any open dispute cases for that account are indicated.
- **Maps to Objective**: Objective 1
- **Priority Rank**: 5

### High-Want Requirements

**REQ-06**: Currency Normalization for Threshold Logic

- **Problem to Solve**: In multi-currency environments, the €10,000 threshold may be applied inconsistently across document currencies.
- **User Story**: As an AR specialist, I need the €10,000 high-value threshold to be applied consistently across all currencies so that prioritization is reliable regardless of the invoice currency.
- **Priority Rank**: 1

**REQ-07**: Aging Trend Indication

- **Problem to Solve**: Collections managers cannot see whether the overdue portfolio is improving or worsening over time from within the agent.
- **User Story**: As a collections manager, I need an indication of whether total overdue balances have increased or decreased since the last query period so that I can assess collections momentum.
- **Priority Rank**: 2

---

## Non-Functional Requirements

### Performance

- **Latency**: The agent should return prioritized overdue results and the executive summary within the standard agent response time envelope (target: <10 seconds for typical portfolio sizes).
- **Throughput**: The extension must support concurrent queries from multiple AR specialists without degradation.

### Reliability

- **Fallback**: If the S/4HANA APIs are unavailable, the agent must clearly communicate that live data cannot be retrieved rather than returning stale or empty results silently.

### Explainability

- **Traceability**: Each flagged account must display its overdue age and balance so users understand why it was prioritized.
- **Decision Logging**: Prioritization events (accounts flagged, threshold applied) should be logged for observability via the milestone instrumentation defined below.

---

## Solution Architecture

**Architecture Overview:**
A declarative agent extension targets the existing SAP Receivables Payables Clearing Agent. The extension adds custom instructions (prioritization and summary rules) and additional MCP tools that query SAP S/4HANA APIs for dunning, credit management, and dispute data. No base agent source code is modified.

**Key Components:**

- **Agent Extension (extension.yaml + asset.yaml)**: Declarative descriptor that augments the base agent with custom instructions, additional tools, and an optional post-execution hook.
- **Custom Instructions**: Define the 30-day overdue flagging rule, €10,000 high-value classification, and executive summary formatting behavior.
- **MCP Tools**: Expose SAP S/4HANA APIs for contract accounting dunning data, credit management master data, and dispute management to the agent.
- **SAP Receivables Payables Clearing Agent (base)**: The existing extensible agent (`sap.agtrpc:agent:receivables-payables-clearing-agent:v1`, v1.0.0). Not modified.
- **SAP S/4HANA Cloud**: Source system providing open item, dunning, credit management, and dispute data via APIs.

**Integration Points:**

- Contract Accounting Dunning API (`sap.s4:apiResource:CADUNNING_0001:v1`): read overdue items and aging data
- Credit Management Master Data API (`sap.s4:apiResource:API_CRDTMBUSINESSPARTNER:v1`): read credit limit, exposure, and risk category for high-priority accounts
- Dispute Management API (`sap.s4:apiResource:CE_API_DISPUTE_MANAGE_0001:v1`): read open disputes for flagged accounts

### Agent Extensibility & Instrumentation

**Agent Extensibility:**
The extension targets the confirmed extensibility contract of the base agent:
- `instructionSupported: true` — custom collections prioritization logic delivered via instruction
- `tools.additions.enabled: true` — MCP tools for dunning, credit, and dispute data added via extension
- `supportedHooks: [agent_pre_hook, agent_post_hook]` — post-hook available for executive summary generation if needed

The extension is independently deployable and does not alter the base agent. Future capabilities (e.g., automated dunning triggers, payment prediction) can be added as further instruction or tool augmentations.

**Business Step Instrumentation:**
All key business steps emit structured log statements. See the Milestones section for the full log definitions.

### Automation & Agent Behaviour

**Automation Level:** Rule-based with AI-assisted natural language interface

**Actions the system performs without human approval:**
- Queries SAP S/4HANA for open receivables data on user request
- Applies 30-day and €10,000 threshold rules to classify and sort accounts
- Formats and returns the executive collections summary inline

**Actions that require human review or approval:**
- All collections actions (calls, dunning letters, escalations) remain with the human specialist
- No write operations are performed by the extension

**Model or engine used:** SAP Generative AI Hub (via base agent infrastructure); rule logic embedded in extension instructions

**Knowledge & data sources accessed:**
- SAP S/4HANA Cloud: open item and dunning data, credit management master data, dispute cases

**Guardrails & fail-safes:**
- The extension is read-only — it does not post, clear, or modify any financial document
- If API data is unavailable, the agent must state this explicitly rather than returning partial or silent results
- Currency conversion: the €10,000 threshold is applied per document currency in the initial release; multi-currency normalization is a high-want requirement (REQ-06)
- The agent must not contact customers or trigger external communications

---

## Milestones

### M1: Prioritization Logic Active

- **Description**: The agent extension correctly identifies overdue customer receivables exceeding 30 days and applies the €10,000 high-value classification threshold.
- **Achieved when**: A test query returns a prioritized list of overdue accounts with HIGH PRIORITY flags correctly applied to balances > €10,000.
- **Log on achievement**: `M1.achieved: collections prioritization logic active — overdue flagging and high-value threshold applied`
- **Log on miss**: `M1.missed: prioritization logic did not execute — overdue items not flagged or threshold not applied`

### M2: Executive Summary Delivered

- **Description**: The agent returns a structured executive collections summary in the conversational response, including aging buckets, flagged customer count, total overdue amount, and top 5 debtors.
- **Achieved when**: A collections summary request returns all five required elements in a structured, scannable format within the agent response.
- **Log on achievement**: `M2.achieved: executive collections summary returned — aging buckets, top debtors, and totals present`
- **Log on miss**: `M2.missed: executive summary incomplete or not returned — one or more required elements absent`

### M3: Extension Deployed

- **Description**: The agent extension is live and operational against the production Receivables Payables Clearing Agent instance.
- **Achieved when**: The extension is successfully deployed and a live query to the production agent returns prioritized overdue data and a collections summary.
- **Log on achievement**: `M3.achieved: extension deployed and operational against production agent instance`
- **Log on miss**: `M3.missed: extension deployment failed or production agent not responding as extended`

---

## Risks, Assumptions, and Dependencies

### Risks

- **API availability**: Key AR APIs (Receivables, Customer Invoice, Open Items REST) are marked as unavailable in landscape discovery. If dunning and credit APIs are also restricted, the extension's data coverage will be limited. Mitigation: validate S/4HANA API connectivity before specification implementation.
- **Currency conversion gap**: The €10,000 threshold applied per document currency may produce inconsistent prioritization in multi-currency portfolios. Mitigation: document the assumption clearly; REQ-06 addresses the full normalization requirement.
- **Agent response time**: Large open item portfolios may exceed acceptable response latency if not paginated or filtered server-side. Mitigation: apply server-side filters (overdue > 30 days) in API queries rather than client-side filtering.

### Assumptions (Validate These)

- The SAP Receivables Payables Clearing Agent remains at v1.0.0 and its extensibility contract (instruction, tool additions, hooks) is stable.
- The Contract Accounting Dunning API (`CADUNNING_0001:v1`) is accessible in the customer's S/4HANA landscape and returns sufficient aging and balance data for prioritization.
- The credit management and dispute management APIs are accessible with the required authorizations.
- The executive summary output is acceptable as plain structured text within the conversational response (no chart rendering required).

### Dependencies

- SAP Receivables Payables Clearing Agent (base): must be deployed and accessible
- SAP S/4HANA Cloud: source system connectivity and API authorization setup
- MCP tool registration: APIs must be registered as MCP servers or wired via the extension tooling before the extension can invoke them

---

## Open Questions

- Are there specific customer segments or company codes that should be excluded from the overdue flagging logic (e.g., intercompany accounts)?
- Should the top 5 debtors in the executive summary be based on total overdue balance or on the balance of the single oldest invoice?
- Is there a preferred date reference for aging calculations — document date, due date, or baseline date?

---

## Appendix

### Glossary

- **Overdue receivable**: An open customer invoice or balance where the due date has passed by more than the specified threshold (default: 30 days).
- **High-priority account**: A customer with total overdue balance exceeding €10,000 and overdue by more than 30 days.
- **Executive collections summary**: A structured snapshot of the collections portfolio including total overdue amount, flagged customer count, top 5 debtors, and aging bucket breakdown.
- **Agent Extension**: A declarative set of instructions and tool configurations that augment the behavior of a base SAP agent without modifying its source code.
- **Aging buckets**: Groupings of overdue balances by age: 31–60 days, 61–90 days, and over 90 days.

### References

- SAP Receivables Payables Clearing Agent: `sap.agtrpc:agent:receivables-payables-clearing-agent:v1`
- Contract Accounting Dunning API: `sap.s4:apiResource:CADUNNING_0001:v1`
- Credit Management Master Data API: `sap.s4:apiResource:API_CRDTMBUSINESSPARTNER:v1`
- Dispute Management API: `sap.s4:apiResource:CE_API_DISPUTE_MANAGE_0001:v1`
- SAP Help: Collections Management in SAP S/4HANA Cloud
- RBA Sub-process: BPS-366 — Process accounts receivables and collect payment
