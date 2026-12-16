# Product Requirements Document (PRD)

**Title:** Customer Billing Inquiry AI Agent
**Date:** 2026-12-15
**Owner:** Billing & Customer Service Product Owner
**Solution Category:** AI Agent

---

## Product Purpose & Value Proposition

**Elevator Pitch:**
Customer service representatives and billing specialists spend up to 10 minutes per inquiry navigating multiple SAP screens to find invoice statuses, payment histories, and overdue balances. This agent gives them instant, conversational access to that data — cutting response time to under a minute and directly accelerating collections.

**Business Need:**
Routine billing inquiries and overdue account identification require manual navigation across SAP S/4HANA screens. This creates a bottleneck that delays customer responses and slows down the accounts receivable collections cycle. No standard SAP conversational layer exists for this use case — a custom AI agent is required.

**Expected Value:**
- Average billing inquiry response time reduced from 10 minutes to under 1 minute
- Overdue AR balance reduced by 15% within 3 months of go-live
- Manual lookup errors eliminated across billing documents and payment statuses

**Product Objectives (Prioritized):**
1. Enable instant, natural-language lookup of invoice status, payment history, and billing document details via a conversational AI agent
2. Surface overdue balances and aging summaries to support proactive collections activity
3. Identify and flag customers with overdue balances so billing specialists know who to follow up with
4. Eliminate manual screen navigation for routine billing inquiries across both user roles

---

## Business Metrics

| Metric | Baseline | Target | Timeline | Process / Capability | Source |
|--------|----------|--------|----------|----------------------|--------|
| Avg. response time to billing inquiries | 10 minutes | < 1 minute | — | Customer Billing Inquiry Handling | user |
| Overdue AR balance reduction | — | -15% | 3 months | Accounts Receivable Collections | user |
| Manual lookup errors | > 0 | 0 (eliminated) | — | Billing Document & Payment Status Lookup | user |

---

## User Profiles & Personas

### Primary Persona: Casey — Customer Service Representative

Casey is a 31-year-old customer service representative handling 50–70 inbound customer contacts per day, many of which involve billing questions such as "Where is my invoice?" or "Why hasn't my payment been applied?". Casey works in a contact centre environment and is expected to resolve inquiries quickly. Currently, Casey must switch between multiple SAP screens to find the right billing document, check its status, and cross-reference payment records — a process that takes 8–12 minutes per inquiry. Casey is comfortable with chat tools and digital assistants and would readily adopt a conversational agent if it reliably returns accurate answers. Success for Casey means resolving a billing call in under a minute without putting the customer on hold.

### Secondary Persona: Morgan — Billing Specialist / AR Specialist

Morgan is a 38-year-old billing and accounts receivable specialist responsible for managing open invoices, following up with overdue accounts, and supporting the month-end close. Morgan's day involves identifying which customers are overdue, prioritising collections outreach, and resolving billing disputes. Today, Morgan manually compiles overdue account lists from SAP and cross-references payment statuses — a process prone to oversight and delays. Morgan needs a faster way to identify and act on overdue balances. Success for Morgan means having a reliable, up-to-date view of overdue AR at any time and being able to quickly pull the supporting billing detail needed to contact customers.

### Other User Types

- **AR Manager / Collections Lead**: Monitors team performance against AR reduction targets; benefits from agent-surfaced overdue summaries to guide team priorities.

---

## User Goals & Tasks

### For Casey (Customer Service Representative):

**Goals:**
- Resolve customer billing inquiries accurately and in under 1 minute
- Retrieve invoice status or payment confirmation without navigating SAP screens

**Key Tasks:**
- Ask the agent for the status of a specific invoice by invoice number or customer name
- Retrieve billing document details (amounts, line items, due dates) to answer customer questions
- Confirm whether a customer payment has been received and applied

### For Morgan (Billing Specialist / AR Specialist):

**Goals:**
- Identify overdue accounts quickly and prioritise collections outreach
- Access accurate payment history to support dispute resolution
- Reduce the time spent manually compiling collections lists

**Key Tasks:**
- Request an overdue balance summary or aging report for a customer or account group
- Ask the agent to flag customers with balances past due for collections follow-up
- Retrieve payment history for a specific customer to resolve a dispute or confirm payment receipt

---

## Product Principles

1. **Read before you act**: The agent operates in read-only mode against SAP S/4HANA — it surfaces information; it does not create, modify, or delete records.
2. **Answer the question asked**: Responses are concise and directly address the query. The agent does not over-explain or offer unsolicited analysis.
3. **Accuracy over speed**: If data is unavailable or ambiguous, the agent says so clearly rather than returning a potentially incorrect answer.
4. **Designed for extension**: Capabilities are built as modular tools so that future functions (e.g., dispute creation, payment reminders) can be added without redesigning the agent.

---

## Business Context

**Current State:**
Customer service representatives and billing specialists navigate multiple SAP S/4HANA screens to look up billing documents, payment statuses, and overdue balances. Each lookup takes 8–12 minutes and is error-prone due to manual screen-switching. There is no unified interface that combines billing, payment, and AR data into a single conversational experience.

**Strategic Alignment:**
This initiative directly supports the organisation's accounts receivable reduction targets and customer service efficiency goals. Faster inquiry resolution improves customer satisfaction; faster overdue identification accelerates cash collection.

**Success Criteria:**
See Business Metrics section above.

---

## Goals and Non-Goals

### Goals (In Scope)

- Conversational lookup of invoice status by customer name or invoice number
- Retrieval of billing document details (amounts, line items, due dates)
- Surfacing overdue balances and aging summaries on request
- Payment history queries by customer
- Agent-side logic to identify and flag customers with overdue balances for collections follow-up
- Integration with SAP S/4HANA Cloud Public Edition via OData APIs (Billing Document, Payment Advice, Billing Document Request)

### Non-Goals (Out of Scope)

- Creating, editing, or cancelling billing documents or payments in SAP S/4HANA
- Write-back to SAP Collections Management workflows
- Customer self-service portal or external customer-facing interface
- Automated outbound collections communication (emails, letters)
- Real-time streaming of AR data or event-driven alerts

---

## Requirements

### Must-Have Requirements

**REQ-01**: Invoice Status Lookup

- **Problem to Solve**: Casey cannot quickly confirm the status of a customer invoice without navigating multiple SAP screens, causing delays on customer calls.
- **User Story**: As a customer service representative, I need to ask the agent for the status of an invoice by invoice number or customer name so that I can answer the customer immediately without putting them on hold.
- **Acceptance Criteria**:
  - Given a valid invoice number or customer name, when I ask the agent for the invoice status, then the agent returns the invoice number, status (e.g., open, paid, partially paid, overdue), amount, currency, and due date.
  - Given an invalid or non-existent invoice number, when I ask the agent, then the agent responds clearly that no matching invoice was found.
- **Maps to Objective**: Objective 1
- **Priority Rank**: 1

---

**REQ-02**: Billing Document Detail Retrieval

- **Problem to Solve**: Casey needs billing document line item details (amounts, items, due dates) to answer detailed customer questions but cannot retrieve them quickly.
- **User Story**: As a customer service representative, I need to retrieve full billing document details including line items, amounts, and due dates so that I can answer specific customer questions without escalating.
- **Acceptance Criteria**:
  - Given a billing document number, when I ask the agent for details, then the agent returns line items, amounts per item, total amount, currency, and due date.
- **Maps to Objective**: Objective 1
- **Priority Rank**: 2

---

**REQ-03**: Payment History Query

- **Problem to Solve**: Morgan needs to verify payment history during dispute resolution but spends significant time cross-referencing payment records manually.
- **User Story**: As a billing specialist, I need to query the payment history for a customer so that I can resolve disputes accurately and confirm payment receipt.
- **Acceptance Criteria**:
  - Given a customer name or account number, when I ask the agent for payment history, then the agent returns a list of payments with dates, amounts, applied invoice references, and payment methods.
- **Maps to Objective**: Objective 1
- **Priority Rank**: 3

---

**REQ-04**: Overdue Balance and Aging Summary

- **Problem to Solve**: Morgan must manually compile overdue account lists from SAP, which is time-consuming and delays collections outreach.
- **User Story**: As a billing specialist, I need to retrieve overdue balances and aging summaries for a customer or account group so that I can prioritise collections activity without manual data compilation.
- **Acceptance Criteria**:
  - Given a customer name or account number, when I ask the agent for overdue balances, then the agent returns total overdue amount, aging buckets (e.g., 0–30, 31–60, 61–90, 90+ days), and a list of overdue invoices with their due dates.
- **Maps to Objective**: Objectives 2 and 3
- **Priority Rank**: 4

---

**REQ-05**: Collections Flagging

- **Problem to Solve**: Morgan has no quick way to identify which customers need immediate collections follow-up without manually reviewing AR lists.
- **User Story**: As a billing specialist, I need the agent to identify and present customers with overdue balances so that I know exactly who to contact for collections without compiling lists manually.
- **Acceptance Criteria**:
  - When I ask the agent to show customers with overdue balances, the agent returns a list of customers with their overdue amounts and oldest outstanding invoice date.
  - The agent clearly indicates each customer's overdue status based on current billing data from SAP S/4HANA.
- **Maps to Objective**: Objectives 2 and 3
- **Priority Rank**: 5

---

**REQ-06**: Conversational Interface

- **Problem to Solve**: Both user roles need a single, easy-to-use interface to access billing data without specialist SAP knowledge.
- **User Story**: As a customer service representative or billing specialist, I need to interact with a conversational AI assistant in natural language so that I can access billing information without SAP screen navigation.
- **Acceptance Criteria**:
  - The agent understands natural language questions about invoices, payments, and balances.
  - The agent responds in plain language appropriate for a business user.
  - The agent handles follow-up questions within the same conversation context.
- **Maps to Objective**: Objectives 1, 2, 3, and 4
- **Priority Rank**: 6

---

### High-Want Requirements

**REQ-07**: Multi-Invoice Summary per Customer

- **Problem to Solve**: Morgan often needs a full picture of a customer's billing relationship, not just a single invoice.
- **User Story**: As a billing specialist, I need to request a summary of all open invoices for a customer so that I can assess their total outstanding exposure in one interaction.
- **Priority Rank**: 1

---

**REQ-08**: Contextual Follow-Up Questions

- **Problem to Solve**: Users need to drill into details after an initial answer without repeating context.
- **User Story**: As a user, I need to ask follow-up questions like "Show me the line items for that invoice" without re-entering the invoice number so that my conversation flows naturally.
- **Priority Rank**: 2

---

## Non-Functional Requirements

### Performance

- **Latency**: Agent responds to billing queries in under 5 seconds (95th percentile)
- **Throughput**: Supports concurrent use by customer service and billing teams during peak hours

### Reliability

- **Availability**: Agent available during business hours; graceful degradation with a user-facing message if SAP APIs are unreachable
- **Fallback**: If an API call fails, the agent informs the user clearly and suggests contacting SAP directly

### Explainability

- **Traceability**: All agent responses are traceable to the SAP S/4HANA API call that produced them
- **Decision Logging**: Each query and response is logged with the tool invoked and the data returned
- **Uncertainty Communication**: The agent states when data is incomplete (e.g., AR Open Items API unavailable) rather than returning partial results silently

---

## Solution Architecture

**Architecture Overview:**
A Python-based conversational AI agent built on the A2A protocol. The agent connects to SAP S/4HANA Cloud Public Edition via custom MCP translation files generated from OData API specifications. No pre-built MCP servers exist for the target APIs; translation files must be created as part of the build.

**Key Components:**

- **AI Agent (Python, A2A protocol)**: Core conversational engine; handles intent recognition, tool orchestration, and response generation
- **MCP Translation File — Billing Document** (`CE_BILLINGDOCUMENT_0001`): Provides invoice status and billing document detail lookup tools
- **MCP Translation File — Payment Advice** (`CE_PAYMENTADVICE_0001`): Provides payment history query tools
- **MCP Translation File — Billing Document Request** (`CE_BILLINGDOCUMENTREQUEST_0001`): Provides billing document request lookup for overdue balance surfacing

**Integration Points:**

- **SAP S/4HANA Cloud Public Edition**: Read-only OData queries via authenticated API calls; data flows from S/4HANA to the agent on demand
- **SAP Generative AI Hub**: LLM inference for natural language understanding and response generation

**Deployment Environments:**

- **Development**: Connected to SAP S/4HANA sandbox/test tenant; isolated from production data
- **Production**: Connected to SAP S/4HANA production tenant; read-only access enforced

---

### Agent Extensibility & Instrumentation

**Agent Extensibility:**
The agent is designed with modular, independently invokable tools — one per MCP translation file. This allows future capabilities (e.g., dispute creation, payment reminders, credit management queries) to be added as new tools without modifying existing ones. Extension points:
- New MCP tools can be registered to the agent to extend its data access scope
- System prompt guardrails are externalised and configurable to adjust agent behaviour without code changes
- Conversation context handling is decoupled from tool logic to allow UI or channel changes (e.g., adding a web UI or SAP Fiori integration)

**Business Step Instrumentation:**
All significant business steps must emit structured log statements following the pattern: `[MILESTONE_ID].[achieved|missed]: [description]`. This enables observability of agent behaviour in production and supports monitoring against business metrics.

See the **Milestones** section for the full definition of each instrumented step.

---

### Automation & Agent Behaviour

**Automation Level:** Autonomous agent (read-only)

**Actions the system performs without human approval:**
- Querying SAP S/4HANA for invoice status, billing document details, payment history, and overdue balances
- Identifying and presenting customers with overdue balances based on billing data

**Actions that require human review or approval:**
- All collections outreach decisions remain with the billing specialist — the agent provides information, not instructions
- Any action that would modify SAP data (out of scope at this stage)

**Model or engine used:** LLM via SAP Generative AI Hub (e.g., GPT-4o or equivalent model available on the hub)

**Knowledge & data sources accessed:**

- **SAP S/4HANA Cloud Public Edition — Billing Documents**: Invoice status, line items, amounts, due dates; owned by the Finance / Billing team
- **SAP S/4HANA Cloud Public Edition — Payment Advice**: Payment records, applied invoices, payment dates; owned by the Finance / AR team
- **SAP S/4HANA Cloud Public Edition — Billing Document Requests**: Billing request data supporting overdue balance identification; owned by Finance / Billing team

**Tools or connectors invoked:**

- **Billing Document tool** (via `CE_BILLINGDOCUMENT_0001` MCP): Read-only lookup of invoice status and billing document details — no side effects
- **Payment Advice tool** (via `CE_PAYMENTADVICE_0001` MCP): Read-only query of payment history — no side effects
- **Billing Document Request tool** (via `CE_BILLINGDOCUMENTREQUEST_0001` MCP): Read-only lookup of billing requests for overdue balance surfacing — no side effects

**Guardrails & fail-safes:**
- The agent never creates, modifies, or deletes any record in SAP S/4HANA — all operations are strictly read-only
- If an API call returns no results, the agent communicates this clearly rather than inferring or estimating
- If the agent cannot determine which customer or invoice the user is referring to, it asks for clarification before invoking a tool
- If the AR Open Items API is unavailable at runtime, the agent falls back to billing document data for overdue approximation and informs the user of the limitation

---

## Governance, Risk & Compliance

**Data Handling:**
- The agent accesses billing and payment data from SAP S/4HANA; no data is stored or cached by the agent beyond the active conversation session
- No PII beyond customer account identifiers and invoice numbers is processed; full customer personal data is not retrieved or displayed
- Data residency follows the SAP S/4HANA Cloud Public Edition tenant configuration

**Compliance Frameworks:**
- Access to SAP S/4HANA APIs must be controlled via SAP BTP service bindings and principal propagation where applicable
- Audit logging of agent queries must be enabled to support internal controls over AR data access

---

## Milestones

### M1: Invoice Status Query Functional

- **Description**: The agent can successfully retrieve and return invoice status from SAP S/4HANA by invoice number or customer name
- **Achieved when**: A test query returns correct invoice status, amount, and due date from the live S/4HANA API
- **Log on achievement**: `M1.achieved: invoice status query functional — billing document tool responding correctly`
- **Log on miss**: `M1.missed: invoice status query failed — billing document tool not responding or returning errors`

### M2: Overdue Balance Lookup Functional

- **Description**: The agent can retrieve overdue balances and aging summaries for a customer on request
- **Achieved when**: A test query returns overdue amounts and aging buckets for a known overdue account
- **Log on achievement**: `M2.achieved: overdue balance lookup functional — aging data returned successfully`
- **Log on miss**: `M2.missed: overdue balance lookup failed — data unavailable or AR Open Items API not accessible`

### M3: Collections Flagging Active

- **Description**: The agent can identify and present a list of customers with overdue balances for collections follow-up
- **Achieved when**: The agent returns a correctly filtered list of customers with overdue amounts when prompted
- **Log on achievement**: `M3.achieved: collections flagging active — overdue customer list returned correctly`
- **Log on miss**: `M3.missed: collections flagging failed — unable to identify overdue customers from available data`

### M4: Go-Live with Both User Roles

- **Description**: Both customer service representatives and billing specialists are actively using the agent in production
- **Achieved when**: At least one successful production interaction is logged for each user role
- **Log on achievement**: `M4.achieved: go-live complete — both CSR and billing specialist roles have active production usage`
- **Log on miss**: `M4.missed: go-live incomplete — one or both user roles have not yet used the agent in production`

---

## Risks, Assumptions, and Dependencies

### Risks

- **AR Open Items API unavailability**: The Accounts Receivable Open Items REST API was marked unavailable in the current landscape. Aging summaries may need to be approximated from Billing Document and Payment Advice data, which could affect completeness of overdue reporting.
- **Collections flagging accuracy**: Since no direct Collections Management write API exists, flagging relies on agent-side logic filtering overdue items. This is a soft flag only — it does not update SAP Collections Management records.
- **API authentication scope**: Access to billing and AR OData APIs requires appropriate SAP BTP credentials and authorisations; delays in provisioning could affect the build timeline.

### Assumptions (Validate These)

- SAP S/4HANA Cloud Public Edition OData APIs (`CE_BILLINGDOCUMENT_0001`, `CE_PAYMENTADVICE_0001`, `CE_BILLINGDOCUMENTREQUEST_0001`) are accessible and authorised in the target landscape
- The LLM model available via SAP Generative AI Hub is sufficient for natural language billing query understanding
- Users interact with the agent via a supported channel (e.g., SAP Build, internal chat tool); no external channel integration is assumed

### Dependencies

- SAP S/4HANA Cloud Public Edition tenant with active Billing and AR modules
- SAP BTP subaccount with SAP Generative AI Hub access
- API credentials and service bindings for target OData APIs
- MCP translation files generated from OData API specifications (`CE_BILLINGDOCUMENT_0001`, `CE_PAYMENTADVICE_0001`, `CE_BILLINGDOCUMENTREQUEST_0001`)

---

## Open Questions

- Can the `CE_BILLINGDOCUMENTREQUEST_0001` API be used to approximate AR aging buckets when the dedicated Open Items API is unavailable? This must be validated with the S/4HANA API documentation during the specification phase.
- What is the preferred user interface channel for the agent (SAP Build Joule, internal chat tool, or other)?
- Are there data authorisation restrictions that should limit which customers or invoices a given user can query through the agent?

---

## Appendix

### Glossary

- **AR**: Accounts Receivable — amounts owed to the company by customers for goods or services delivered
- **Aging summary**: A breakdown of overdue balances by time buckets (e.g., 0–30 days, 31–60 days, 61–90 days, 90+ days)
- **Billing document**: A document in SAP S/4HANA recording a completed billing transaction (invoice, credit memo, debit memo)
- **MCP translation file**: A configuration artifact that exposes an OData API as a set of callable tools for an AI agent
- **A2A protocol**: Agent-to-Agent protocol — the communication standard used by the Python-based AI agent

### References

- SAP S/4HANA Cloud Public Edition — Billing Document API: `sap.s4:apiResource:CE_BILLINGDOCUMENT_0001:v1`
- SAP S/4HANA Cloud Public Edition — Payment Advice API: `sap.s4:apiResource:CE_PAYMENTADVICE_0001:v1`
- SAP S/4HANA Cloud Public Edition — Billing Document Request API: `sap.s4:apiResource:CE_BILLINGDOCUMENTREQUEST_0001:v1`
- SAP RBA — Lead to Cash E2E: BPS-363 (Manage Customer Invoices), BPS-366 (Process AR & Collect Payment)
