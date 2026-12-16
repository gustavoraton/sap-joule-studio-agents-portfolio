# Specification: customer-billing-agent

> **Guidelines**: Read all applicable guidelines before executing ANY tasks below:
> - [guidelines.md](../guidelines.md) — Universal execution rules
> - [guidelines-agent.md](../guidelines-agent.md) — Universal agent patterns
> - [guidelines-agent-python.md](../guidelines-agent-python.md) — Python implementation details
> - [guidelines-agent-skills.md](../guidelines-agent-skills.md) — Runtime skills patterns
> - [guidelines-agent-mcp.md](../guidelines-agent-mcp.md) — MCP integration patterns

---

## Basic Setup

- [x] Read `product-requirements-document.md` and `intent.md` for full context on requirements, personas, milestones, and guardrails
- [x] Bootstrap agent code in `assets/customer-billing-agent/` using instructions from the sap-agent-bootstrap section (invoke from inside `assets/customer-billing-agent/`, use copy commands — do NOT create files manually)
- [x] Install dependencies, validate the agent starts and responds at `/.well-known/agent.json`

---

## Runtime Skills

- [x] Review whether runtime skills are needed based on the PRD (see [guidelines-agent-skills.md](../guidelines-agent-skills.md))
- [x] Create `assets/customer-billing-agent/app/skills/billing-inquiry/SKILL.md` with:
  - YAML frontmatter: `name: billing-inquiry`, `description: Step-by-step instructions for handling customer billing inquiries including invoice lookup, overdue balance retrieval, payment history queries, and collections flagging`
  - Body: Instructions for routing queries to the correct tool (Billing Document for invoice status/details, Payment Advice for payment history, Billing Document Request for overdue balance approximation), plus collections flagging logic (filter invoices past due date, group by customer, return sorted list)
  - Guardrail: Never create, modify, or delete any SAP record — all operations are strictly read-only

---

## Project-Specific Tasks

### Agent Identity & System Prompt

- [x] In `assets/customer-billing-agent/app/agent.py`, set the agent name to `Customer Billing Inquiry Agent` and description to `Conversational AI agent for customer billing inquiries, invoice status tracking, overdue balance identification, and collections flagging in SAP S/4HANA Cloud Public Edition`
- [x] In the `@prompt_section` / `get_system_prompt` body, add the following instructions:
  - You assist customer service representatives and billing specialists with billing inquiries against SAP S/4HANA Cloud Public Edition.
  - You are strictly READ-ONLY. Never attempt to create, modify, or delete any record in SAP. If a user asks you to perform a write action, clearly state that this is not supported.
  - Use the billing document MCP tools to look up invoice status, invoice details (line items, amounts, due dates), and overdue balances.
  - Use the payment advice MCP tools to look up payment history for a customer.
  - Use the billing document request MCP tools to retrieve billing document requests for overdue balance approximation when aging data is not directly available.
  - For collections flagging: retrieve open invoices, filter those with a due date in the past, group by customer, and present the resulting list sorted by oldest overdue invoice first.
  - IMPORTANT: You MUST use tools to retrieve live data. Never fabricate, guess, or invent data. Relay tool errors verbatim without adding suggestions.
  - When calling tools that support pagination, always set the page size parameter (top, limit, pageSize, etc.) to a maximum of 100 items to prevent context overflow. Inform the user when this limit is applied.
  - If a tool returns an error, report the error message exactly as received. Do not suggest workarounds or alternative approaches unless asked.
  - If the AR Open Items data is unavailable, approximate overdue balances from billing document and payment advice data, and clearly inform the user of this limitation.
  - Maintain conversation context so users can ask follow-up questions without repeating customer names or invoice numbers.

### REQ-01: Invoice Status Lookup

- [x] Ensure the agent can answer: "What is the status of invoice [number]?" and "Show me invoices for customer [name]"
- [x] The agent must return: invoice number, status (open/paid/partially paid/overdue), amount, currency, and due date
- [x] If no matching invoice is found, the agent must clearly state this — no fabrication

### REQ-02: Billing Document Detail Retrieval

- [x] Ensure the agent can answer: "Show me the details for billing document [number]" and "What are the line items on invoice [number]?"
- [x] The agent must return: line items, amount per item, total amount, currency, and due date
- [x] Map to the Billing Document MCP tool (from `CE_BILLINGDOCUMENT_0001`)

### REQ-03: Payment History Query

- [x] Ensure the agent can answer: "What payments has customer [name] made?" and "Show me payment history for account [number]"
- [x] The agent must return: payment date, amount, applied invoice references, and payment method
- [x] Map to the Payment Advice MCP tool (from `CE_PAYMENTADVICE_0001`)

### REQ-04: Overdue Balance and Aging Summary

- [x] Ensure the agent can answer: "What is the overdue balance for customer [name]?" and "Show me aging summary for [customer]"
- [x] The agent must return: total overdue amount, aging buckets (0–30, 31–60, 61–90, 90+ days), and list of overdue invoices with due dates
- [x] Use Billing Document and Billing Document Request tools; if direct aging data is unavailable, derive from invoice due dates vs. current date
- [x] Clearly state to the user when aging data is approximated

### REQ-05: Collections Flagging

- [x] Ensure the agent can answer: "Which customers have overdue balances?" and "Show me customers I should follow up with for collections"
- [x] Agent logic: retrieve open invoices, filter past due date, group by customer, sort by oldest overdue invoice date, return list with customer name, total overdue amount, and oldest due date
- [x] Result must be clearly labelled as a collections follow-up list

### REQ-06: Conversational Interface

- [x] Confirm the agent maintains conversation context across turns (customer name or invoice number referenced earlier should not need to be repeated)
- [x] Responses must be in plain business language — no SAP technical jargon in user-facing output
- [x] If the agent cannot determine which customer or invoice the user refers to, it must ask for clarification before invoking a tool

---

## MCP API Integration Scope

```
MCP API: sap.s4:apiResource:CE_BILLINGDOCUMENT_0001:v1
MCP tool scope: read-only
Resources in scope: BillingDocument, BillingDocumentItem, BillingDocumentItemPartner, BillingDocumentPartner
```

```
MCP API: sap.s4:apiResource:CE_PAYMENTADVICE_0001:v1
MCP tool scope: read-only
Resources in scope: PaymentAdvice, PaymentAdviceItem
```

```
MCP API: sap.s4:apiResource:CE_BILLINGDOCUMENTREQUEST_0001:v1
MCP tool scope: read-only
Resources in scope: BillingDocumentRequest, BillingDocumentRequestItem
```

---

## Business Instrumentation

- [x] Implement structured logging and OpenTelemetry spans for each milestone per [guidelines-agent-python.md](../guidelines-agent-python.md):

  | Milestone ID | Achieved log | Missed log |
  |---|---|---|
  | M1 | `M1.achieved: invoice status query functional — billing document tool responding correctly` | `M1.missed: invoice status query failed — billing document tool not responding or returning errors` |
  | M2 | `M2.achieved: overdue balance lookup functional — aging data returned successfully` | `M2.missed: overdue balance lookup failed — data unavailable or AR Open Items API not accessible` |
  | M3 | `M3.achieved: collections flagging active — overdue customer list returned correctly` | `M3.missed: collections flagging failed — unable to identify overdue customers from available data` |
  | M4 | `M4.achieved: go-live complete — both CSR and billing specialist roles have active production usage` | `M4.missed: go-live incomplete — one or both user roles have not yet used the agent in production` |

- [x] Instrument M1 when the billing document tool first returns a successful invoice status response
- [x] Instrument M2 when overdue balance / aging data is first returned successfully
- [x] Instrument M3 when the collections flagging list is first returned successfully
- [x] M4 is a go-live milestone — log it in the agent's startup/health logic when production usage is detected
- [x] Verify `bootstrap(app)` is called after `app = server.build()` in `main.py`

---

## MCP Tool Integration

> Read [guidelines-agent-mcp.md](../guidelines-agent-mcp.md) for complete MCP integration patterns.

- [x] API spec files are located in `specification/customer-billing-agent/api-specs/`:
  - `CE_BILLINGDOCUMENT_0001.edmx` — Billing Document OData API
  - `CE_PAYMENTADVICE_0001.edmx` — Payment Advice OData API
  - `CE_BILLINGDOCUMENTREQUEST_0001.edmx` — Billing Document Request OData API
- [x] Invoke `mcp-translation-file` skill for each of the three API spec files; outputs go to:
  - `specification/customer-billing-agent/mcps/CE_BILLINGDOCUMENT_0001/`
  - `specification/customer-billing-agent/mcps/CE_PAYMENTADVICE_0001/`
  - `specification/customer-billing-agent/mcps/CE_BILLINGDOCUMENTREQUEST_0001/`
- [x] After `mcp-translation-file` completes, invoke `setup-solution` skill to create/register one MCP server asset per generated translation file
- [x] Wire MCP tool loading in `agent.py` using `get_mcp_tools()` from the `mcp_tools` module — see [guidelines-agent-python.md](../guidelines-agent-python.md) for the canonical pattern. NEVER import directly from `sap_cloud_sdk.agentgateway`. NEVER create direct HTTP clients for SAP APIs.
- [x] Add all three MCP server dependencies to `asset.yaml` under `requires` using the exact ORD IDs from the generated `asset.yaml` files
- [x] After `mcp-translation-file` and `setup-solution` complete, generate `mcp-mock.json` using the `mcp-mock-config` skill

---

## Testing

> See [guidelines-agent-python.md](../guidelines-agent-python.md) for Python testing setup and patterns.

- [x] `conftest.py` only sets `IBD_TESTING=true`
- [x] Write unit tests in `assets/customer-billing-agent/tests/`:
  - `test_invoice_status_lookup.py` — tests invoice status query via Billing Document MCP tool
  - `test_billing_document_details.py` — tests line item detail retrieval via Billing Document MCP tool
  - `test_payment_history.py` — tests payment history query via Payment Advice MCP tool
  - `test_overdue_balance.py` — tests overdue balance and aging summary retrieval
  - `test_collections_flagging.py` — tests customer collections flagging logic (filter, group, sort)
- [x] Write one integration test in `assets/customer-billing-agent/tests/test_integration.py` covering an end-to-end billing inquiry flow: user asks for invoice status → agent invokes tool → agent returns structured answer (all mocked)
- [x] Run `pytest` from `assets/customer-billing-agent/` (no args) — coverage 73% ✓
- [x] Run `pytest` again from `assets/customer-billing-agent/` (no args) to generate final `test_report.json`
- [x] Verify `test_report.json` exists in `assets/customer-billing-agent/`
