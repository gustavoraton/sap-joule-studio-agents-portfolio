# Customer Billing Inquiry AI Agent

Automate customer billing inquiries, invoice status tracking, overdue balance identification, and collections flagging in SAP S/4HANA Cloud Public Edition using a conversational AI agent.

## Business challenge

Customer service representatives and billing specialists spend too much time manually navigating multiple SAP screens to look up billing documents and payment statuses. This delays responses to customers and slows down accounts receivable collections.

## Business Goals & Success Criteria

| Metric | Baseline | Target | Timeline | Process / Capability | Source |
|--------|----------|--------|----------|----------------------|--------|
| Avg. response time to billing inquiries | 10 minutes | < 1 minute | — | Customer Billing Inquiry Handling | user |
| Overdue AR balance reduction | — | -15% | 3 months | Accounts Receivable Collections | user |
| Manual lookup errors | > 0 | 0 (eliminated) | — | Billing Document & Payment Status Lookup | user |

## Key Milestones

| Milestone | Condition |
|-----------|-----------|
| Agent can answer invoice status queries | Agent retrieves invoice details by customer name or invoice number from S/4HANA |
| Overdue balance lookup functional | Agent surfaces aging summaries and overdue balances on request |
| Collections flagging active | Agent identifies and flags customers with overdue balances for follow-up |
| Go-live with both user roles | Customer service reps and billing specialists actively using the agent |

## Business Architecture (RBA)

### End-to-End Process

Lead to Cash (generic)

### Process Hierarchy

```
Lead to Cash (E2E)
└── Invoice to Cash (generic)
    └── Manage customer invoices (generic) [BPS-363]
        └── Invoice customer
    └── Process accounts receivables and collect payment (generic) [BPS-366]
        └── Process accounts receivable (AR)
```

### Summary

The challenge maps to the Invoice to Cash phase of the Lead to Cash E2E, specifically the management of customer invoices and the processing of accounts receivable, both of which are core capabilities of SAP S/4HANA Cloud Public Edition.

## Fit Gap Analysis

| Requirement (business) | Standard asset(s) found | API ORD ID | MCP Server ORD ID | MCP Server Version | Webhook API ORD ID | Data Product ORD ID | Gap? | Notes / assumptions |
|---|---|---|---|---|---|---|---|---|
| Look up invoice status by customer or invoice number | SAP S/4HANA Cloud Public Edition — Customer Invoice Processing (SC1129, SC1999) | `sap.s4:apiResource:CE_BILLINGDOCUMENT_0001:v1` | — | — | — | — | No | Billing Document OData API available; custom MCP translation file needed |
| Show overdue balances and aging summaries | SAP S/4HANA Cloud Public Edition — Open Item Management (SC3503), Collections Management (SC100) | `sap.s4:apiResource:CE_BILLINGDOCUMENTREQUEST_0001:v1` | — | — | — | — | Maybe | No dedicated aging/open items OData API confirmed available; gap in direct AR open items API |
| Answer questions about payment history | SAP S/4HANA Cloud Public Edition — Payment Processing (SC3313), Customer Payment Collaboration (SC2193) | `sap.s4:apiResource:CE_PAYMENTADVICE_0001:v1` | — | — | — | — | No | Payment Advice OData API available |
| Identify and flag customers with overdue balances for collections follow-up | SAP S/4HANA Cloud Public Edition — Collections Management (SC100) | — | — | — | — | — | Yes | No direct collections flagging API found; agent logic or workflow needed |
| Answer questions about billing document details (amounts, line items, due dates) | SAP S/4HANA Cloud Public Edition — Billing Data Management (SC1121, SC1998) | `sap.s4:apiResource:CE_BILLINGDOCUMENT_0001:v1` | — | — | — | — | No | Billing Document API covers line item detail retrieval |
| Conversational AI interface for billing specialists and customer service reps | No standard SAP conversational layer for billing | — | — | — | — | — | Yes | Custom AI agent required; no pre-built SAP conversational billing assistant available |

### Key findings

- SAP S/4HANA Cloud Public Edition natively covers billing data management, invoice processing, collections management, and open item management via standard capabilities.
- Key OData APIs are available for billing documents and payment advice; no MCP servers were found — custom MCP translation files must be generated from the API specs.
- The Accounts Receivable Open Items REST API is marked unavailable in the current landscape, creating a potential gap for aging summaries; this must be validated.
- Collections flagging is not directly addressable via a standard API; agent logic or a downstream n8n workflow may be required.
- A conversational AI agent layer is a confirmed gap — this is the core custom development required.
- All relevant capabilities are within SAP S/4HANA Cloud Public Edition; no additional SAP products are required.

## Recommendations

### Conversational AI Agent for Customer Billing

#### Executive Summary

Build a Python AI agent that queries SAP S/4HANA billing and AR APIs.

#### Recommended Solution

Develop a Python-based conversational AI agent (A2A protocol) that integrates with SAP S/4HANA Cloud Public Edition via OData APIs. The agent will enable customer service representatives and billing specialists to ask natural language questions about invoice status, payment history, billing document details, and overdue balances — without navigating SAP screens manually. MCP translation files will be generated from available API specs (Billing Document, Payment Advice, Billing Document Request). Collections flagging logic will be implemented in the agent's reasoning layer.

#### Problem Statement

Customer service representatives and billing specialists must navigate multiple SAP screens to answer routine billing inquiries and identify overdue accounts, leading to slow customer responses and delayed collections activity.

#### Affected User Roles

- Customer Service Representatives
- Billing Specialists / Accounts Receivable Specialists

#### Important factors

##### Reduces manual effort through automation

The AI agent eliminates the need to navigate multiple SAP screens for routine billing inquiries, freeing specialists for higher-value tasks.

##### Accelerates collections cycle

By instantly surfacing overdue balances and flagging accounts needing follow-up, the agent directly supports reduction of the AR overdue balance.

##### No pre-built MCP servers available

All five relevant APIs lack pre-built MCP servers, meaning custom MCP translation files must be generated as part of the build. This adds initial setup effort but is well-supported by the SAP Build toolchain.

#### Potential risks

##### AR Open Items API unavailability

The Accounts Receivable Open Items REST API was marked unavailable in the current landscape. Aging summaries may need to be approximated from the Billing Document and Payment Advice APIs, which could affect completeness.

##### Collections flagging complexity

There is no direct API for flagging customers in collections. This capability will rely on agent-side logic (filtering overdue items) rather than a direct S/4HANA collections workflow action, which limits write-back integration at this stage.

#### Recommended solution category

AI Agent

#### Intent fit

90%
