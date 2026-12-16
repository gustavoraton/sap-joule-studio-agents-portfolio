"""Integration test: end-to-end billing inquiry flow with mocked MCP tools and LLM."""
import asyncio
import json
import os
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

import pytest


AGENT_ROOT = Path(__file__).parent.parent
MOCK_PATH = AGENT_ROOT / "mcp-mock.json"


def _make_mock_billing_tool():
    """Create a mock LangChain StructuredTool for billing document queries."""
    tool = MagicMock()
    tool.name = "mcp_billing__list_billingdocument_for_sap_self"
    tool.description = "List billing documents from SAP S/4HANA"
    tool.args_schema = None
    return tool


def _make_mock_llm_response(content: str):
    """Create a mock LLM response message."""
    msg = MagicMock()
    msg.content = content
    return msg


@pytest.fixture
def mock_tools():
    return [_make_mock_billing_tool()]


@pytest.fixture
def mock_mcp_data():
    with open(MOCK_PATH) as f:
        return json.load(f)


def test_mcp_mock_json_exists():
    """mcp-mock.json must exist in agent root."""
    assert MOCK_PATH.exists(), "mcp-mock.json not found"


def test_mcp_mock_json_valid(mock_mcp_data):
    """mcp-mock.json must be valid JSON with expected structure."""
    assert "servers" in mock_mcp_data
    assert "metadata" in mock_mcp_data
    assert isinstance(mock_mcp_data["servers"], dict)


def test_agent_can_be_imported(add_agent_to_path):
    """Agent module must be importable."""
    from agent import SampleAgent
    assert SampleAgent is not None


def test_agent_system_prompt_non_empty(add_agent_to_path):
    """System prompt must be non-empty."""
    from agent import get_system_prompt
    prompt = get_system_prompt()
    assert len(prompt) > 100


def test_agent_stream_with_mocked_tools_and_llm(add_agent_to_path, mock_tools):
    """Agent.stream() must yield a completed response with mocked tools and LLM."""
    from agent import SampleAgent

    agent = SampleAgent()

    # Mock the LLM to return a fixed response
    mock_response_msg = _make_mock_llm_response(
        "Invoice 9000000001 — Status: Open, Amount: USD 12,500.00, Due Date: 2024-02-15"
    )

    async def run():
        with patch.object(agent, "_invoke", new_callable=AsyncMock) as mock_invoke:
            mock_invoke.return_value = {
                "messages": [mock_response_msg]
            }
            results = []
            async for chunk in agent.stream(
                "What is the status of invoice 9000000001?",
                context_id="test-context-001",
                tools=mock_tools
            ):
                results.append(chunk)
            return results

    results = asyncio.run(run())
    assert len(results) >= 1
    final = results[-1]
    assert final["is_task_complete"] is True
    assert "9000000001" in final["content"] or "Invoice" in final["content"] or "Open" in final["content"]


def test_agent_stream_no_tools(add_agent_to_path):
    """Agent.stream() must handle empty tool list gracefully."""
    from agent import SampleAgent

    agent = SampleAgent()
    mock_response = _make_mock_llm_response("Tools are temporarily unavailable.")

    async def run():
        with patch.object(agent, "_invoke", new_callable=AsyncMock) as mock_invoke:
            mock_invoke.return_value = {"messages": [mock_response]}
            results = []
            async for chunk in agent.stream(
                "Show me overdue balances",
                context_id="test-context-002",
                tools=[]
            ):
                results.append(chunk)
            return results

    results = asyncio.run(run())
    assert len(results) >= 1
    assert results[-1]["is_task_complete"] is True
