# Specification

> **Guidelines**: Read [guidelines.md](./guidelines.md) before executing ANY tasks below.

Check off items as completed.

> **Scope note:** Both `enable_agent_extension_mcp_server` and `enable_agent_extension_n8n_hooks` feature flags are `false` in this environment. The extension is scoped to **instructions only** — no MCP servers, no n8n workflows. All collections prioritization logic and executive summary formatting is delivered via a custom instruction added to the SAP Receivables Payables Clearing Agent.

## Solution Setup

- [x] Create asset directory: `mkdir -p assets/ar-collections-prioritization-agent-extension/`
- [x] Invoke `setup-solution` skill to create `solution.yaml` and `asset.yaml` for the `ar-collections-prioritization-agent-extension` asset
- [x] Validate `asset.yaml` and `solution.yaml` exist and are well-formed

## Asset Implementation

- [x] Execute `specification/ar-collections-prioritization-agent-extension/specification.md` (all items)
