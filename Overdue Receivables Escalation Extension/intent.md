# AR Collections Prioritization Agent Extension

Extend the SAP Receivables Payables Clearing Agent with custom collections prioritization logic for AR and billing specialists.

## Business challenge

The standard SAP Receivables Payables Clearing Agent handles clearing operations but lacks intelligent collections prioritization. Billing and collections specialists need the agent to automatically flag overdue customer receivables exceeding 30 days, prioritize high-value balances (open invoices or total balance > €10,000 overdue > 30 days) for collections follow-up, and generate an executive collections summary directly in the conversational response — covering total overdue amount, number of flagged customers, top 5 debtors by overdue balance, and aging buckets (31–60, 61–90, and 90+ days).

## Business Goals & Success Criteria

| Metric | Baseline | Target | Timeline | Process / Capability | Source |
|--------|----------|--------|----------|----------------------|--------|
| Average collections cycle | 45 days | 30 days | — | Invoice to Cash / Collections Management | user |
| Overdue AR balances >30 days | — | Reduce by 20% | 3 months | Process Accounts Receivable / Open Item Management | user |
| Manual collections triage time | — | Reduce by 80% | — | Collections Management / AR Prioritization | user |

## Key Milestones

- **Prioritization logic active**: Agent correctly flags overdue items > 30 days and applies €10,000 threshold for high-value classification
- **Executive summary delivered**: Agent returns structured summary with aging buckets, flagged customer count, total overdue amount, and top 5 debtors in conversational response
- **Extension deployed**: Extension live against the production Receivables Payables Clearing Agent instance

## Business Architecture (RBA)

### End-to-End Process

Finance — Invoice to Cash (generic)

### Process Hierarchy

```
Finance (E2E)
└── Invoice to Cash (generic)
    └── Process accounts receivables and collect payment (BPS-366)
        └── Manage and process collections
        └── Manage receivables financing
└── Manage Treasury (generic)
    └── Manage payment, cash and risk (BPS-414)
        └── Manage cash and working capital
```

### Summary

The user's challenge maps directly to the "Invoice to Cash" E2E under Finance, specifically the "Process accounts receivables and collect payment" sub-process (BPS-366). The prioritization and executive summary requirements represent automation and intelligence layered on top of standard collections management capabilities available in SAP S/4HANA Cloud.

## Fit Gap Analysis

| Requirement (business) | Standard asset(s) found | API ORD ID | MCP Server ORD ID | MCP Server Version | Webhook API ORD ID | Data Product ORD ID | Gap? | Notes / assumptions |
|---|---|---|---|---|---|---|---|---|
| Flag overdue receivables > 30 days | Collections Management (SC100 / SC5289) in SAP S/4HANA Cloud | `sap.s4:apiResource:CADUNNING_0001:v1` | — | — | — | — | Yes | No standard agent instruction for 30-day threshold auto-flagging; custom instruction needed |
| Prioritize balances > €10,000 for collections | Open Item Management (SC5084 / SC3503) in SAP S/4HANA Cloud | `sap.s4:apiResource:CADUNNING_0001:v1` | — | — | — | — | Yes | Custom prioritization threshold logic required via extension instruction |
| Credit risk assessment for high-value accounts | Credit Management (SC5633 / SC3083) in SAP S/4HANA Cloud | `sap.s4:apiResource:API_CRDTMBUSINESSPARTNER:v1` | — | — | — | — | No | Standard capability available; accessible via Credit Management Master Data API |
| Executive collections summary (aging buckets, top 5 debtors) | Financial Analytics (SC5664 / SC1763) in SAP S/4HANA Cloud | — | — | — | — | — | Yes | No out-of-the-box agent summary; custom post-hook or instruction response format required |
| Dispute management visibility | Dispute Management (SC89 / SC5423) in SAP S/4HANA Cloud | `sap.s4:apiResource:CE_API_DISPUTE_MANAGE_0001:v1` | — | — | — | — | No | Standard capability available; API accessible |

### Key findings

- The SAP Receivables Payables Clearing Agent (`sap.agtrpc:agent:receivables-payables-clearing-agent:v1`, v1.0.0) is confirmed extensible with custom instructions, additional MCP tools, and pre/post hooks.
- No MCP servers were found for the relevant S/4HANA AR APIs; API integration will need to be wired through the extension tooling.
- The core gaps — 30-day overdue flagging, €10,000 high-value threshold prioritization, and executive summary generation — are not covered by standard agent behavior and require a custom agent extension.
- SAP S/4HANA Cloud (Public or Private Edition) provides the underlying Collections Management, Open Item Management, and Credit Management capabilities that the extension will surface.
- The executive summary should be delivered inline in the agent's conversational response in a structured, scannable format — no external delivery channel needed.

## Recommendations

### Extend the Receivables Payables Clearing Agent with Collections Intelligence

#### Executive Summary

Agent extension adding collections prioritization and executive summary to the standard AR clearing agent.

#### Recommended Solution

Develop a declarative agent extension targeting the SAP Receivables Payables Clearing Agent. The extension will:
1. Add custom instructions defining collections prioritization rules: flag all open receivables overdue > 30 days; mark items with balance > €10,000 as high-priority for immediate collections follow-up.
2. Wire additional MCP tools for querying open items, dunning data, and credit management data from SAP S/4HANA via the available APIs.
3. Configure a post-execution hook or instruction-level response formatting to generate the executive collections summary — total overdue amount, number of flagged customers, top 5 debtors by balance, and aging buckets (31–60, 61–90, 90+ days) — rendered directly in the agent's conversational response.

#### Problem Statement

AR and collections teams currently rely on manual triage to identify and prioritize overdue customers. The existing clearing agent automates clearing but provides no intelligent collections prioritization, leaving specialists without an automated way to focus effort on high-risk, high-value accounts and lacking an at-a-glance executive view of the collections portfolio.

#### Affected User Roles

- Accounts Receivable (AR) Specialists
- Billing Specialists
- Collections Managers

#### Important factors

##### Reduces manual triage through intelligent prioritization

Automated 30-day threshold flagging and €10,000 high-value classification eliminate the need for manual spreadsheet-based collections triage, directly targeting the 80% reduction in triage time.

##### Delivers executive visibility inline in the agent

The structured executive summary (aging buckets, top 5 debtors, flagged customer count, total overdue amount) is surfaced within the conversational agent interface — no additional reporting tool or dashboard access required.

##### Leverages existing extensibility framework

The base agent is confirmed extensible with instructions, tools, and hooks — no source code modification needed. The extension is independently deployable and maintainable.

#### Potential risks

##### API availability for open item and dunning data

Several key AR APIs (Receivables, Customer Invoice, Open Items) are marked as unavailable in the current landscape discovery. If open item data cannot be queried via available APIs, the prioritization logic may be limited in accuracy. This should be validated against the actual S/4HANA system connectivity.

##### Currency conversion for threshold logic

The €10,000 threshold requires consistent currency handling across multi-currency environments. The extension instruction must account for currency conversion or document its assumption (threshold applied per document currency).

#### Recommended solution category

Agent Extension

#### Intent fit

92%
