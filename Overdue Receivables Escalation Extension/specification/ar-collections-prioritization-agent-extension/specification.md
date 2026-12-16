# Specification: ar-collections-prioritization-agent-extension

> **Guidelines**: Read [guidelines.md](../guidelines.md) and [guidelines-agent-extension.md](../guidelines-agent-extension.md) before executing ANY tasks below. Follow all constraints described there throughout execution.

## Basic Setup

- [x] Read the project input (`product-requirements-document.md`, `intent.md`)
- [x] Confirm the base agent to extend:
  - **Agent name**: Receivables Payables Clearing Agent
  - **Agent ordId**: `sap.agtrpc:agent:receivables-payables-clearing-agent:v1`
  - **Agent version**: `1.0.0`

## Feature Flag Verification

- [x] Run `jl feature-flags get enable_agent_extension_mcp_server` — expected: `false`; MCP tool integration is **disabled**; do NOT add `tools` section to `extension.yaml`
- [x] Run `jl feature-flags get enable_agent_extension_n8n_hooks` — expected: `false`; n8n hooks are **disabled**; do NOT add `hooks` section to `extension.yaml`
- [x] Confirm extension scope is **instructions only** — `instruction` is the only capability declared in `capabilityImplementations`

> **Note:** Both MCP server and n8n hooks feature flags are `false` in this environment. The extension will deliver all collections prioritization logic and executive summary formatting exclusively through a custom instruction added to the base agent. No MCP servers, no n8n workflows, no `tools` or `hooks` entries in `extension.yaml`.

## Extension Instruction Authoring

- [x] Author the custom instruction for the `ar-collections-prioritization-agent-extension` covering:

  ### Overdue Flagging Rule (REQ-01)
  - [x] Instruct the agent to identify all open customer receivables where the due date has passed by more than 30 days
  - [x] Include the overdue age in days for each identified item in the response
  - [x] Group results by customer when listing overdue items

  ### High-Value Prioritization Rule (REQ-02)
  - [x] Instruct the agent to classify any customer with a total overdue balance exceeding €10,000 (overdue > 30 days) as **HIGH PRIORITY**
  - [x] Ensure HIGH PRIORITY accounts appear at the top of the response list, sorted by overdue balance descending
  - [x] Document the currency assumption: the €10,000 threshold is applied per document currency (no cross-currency normalization in this release)

  ### Executive Collections Summary (REQ-03)
  - [x] Instruct the agent to generate a structured executive summary when requested, including:
    - Total overdue amount (sum of all open items overdue > 30 days)
    - Number of flagged customers (customers with at least one item overdue > 30 days)
    - Top 5 debtors by overdue balance (customer name, total overdue balance, currency)
    - Aging bucket breakdown: 31–60 days | 61–90 days | 90+ days (count and amount per bucket)
  - [x] Ensure the summary is rendered as a structured, scannable block within the conversational response

  ### Credit Management Context (REQ-04)
  - [x] Instruct the agent to surface available credit management information (credit limit, credit exposure, risk category) alongside HIGH PRIORITY account details when such data is accessible from the base agent's existing knowledge
  - [x] If credit data is unavailable, instruct the agent to state this explicitly rather than omitting the field silently

  ### Dispute Visibility (REQ-05)
  - [x] Instruct the agent to indicate any open dispute cases for flagged accounts
  - [x] If an account has an open dispute, the agent should note the disputed amount and advise the user to exclude it from collections actions

  ### Guardrails
  - [x] Include a guardrail instruction: the agent must never post, clear, modify, or trigger any financial document or transaction — all actions are read-only
  - [x] Include a fallback instruction: if live data from SAP S/4HANA is unavailable, the agent must explicitly state this and must not return stale or partial results silently

## Solution & Asset Setup

- [x] Invoke `setup-solution` skill from the solution root to create `solution.yaml` and `asset.yaml` for `ar-collections-prioritization-agent-extension`
- [x] Confirm `solution.yaml` includes `./assets/ar-collections-prioritization-agent-extension/asset.yaml` in the `assets:` list
- [x] Confirm `assets/ar-collections-prioritization-agent-extension/asset.yaml` has a `requires` entry with:
  - `kind: agent`
  - `ordId: sap.agtrpc:agent:receivables-payables-clearing-agent:v1`
  - `version: 1.0.0`

## Extension YAML Generation

- [x] Invoke the `create-agent-extension` skill from `assets/ar-collections-prioritization-agent-extension/` to generate `extension.yaml` and populate it with:
  - `agent.ordId: sap.agtrpc:agent:receivables-payables-clearing-agent:v1`
  - `capabilityImplementations[0].capabilityId: default`
  - `capabilityImplementations[0].instruction`: the full instruction text authored in the step above
  - **No `tools` section** (feature flag `enable_agent_extension_mcp_server` is `false`)
  - **No `hooks` section** (feature flag `enable_agent_extension_n8n_hooks` is `false`)

## Final Validation

- [x] Verify `assets/ar-collections-prioritization-agent-extension/extension.yaml` is well-formed YAML
- [x] Verify `extension.yaml` does NOT contain `tools` or `hooks` sections
- [x] Verify `extension.yaml` `agent.ordId` matches `sap.agtrpc:agent:receivables-payables-clearing-agent:v1`
- [x] Verify `extension.yaml` `capabilityImplementations[0].capabilityId` is `default`
- [x] Verify `extension.yaml` `capabilityImplementations[0].instruction` is non-empty and contains all five requirement areas: overdue flagging, high-value prioritization, executive summary, credit context, dispute visibility
- [x] Verify `assets/ar-collections-prioritization-agent-extension/asset.yaml` is well-formed and `requires` references the base agent (ordId + version)
- [x] Verify `solution.yaml` `assets:` list includes `./assets/ar-collections-prioritization-agent-extension/asset.yaml`
- [x] Confirm no MCP server assets were created (none should exist — MCP feature flag is `false`)
- [x] Confirm no n8n workflow assets were created (none should exist — hooks feature flag is `false`)
