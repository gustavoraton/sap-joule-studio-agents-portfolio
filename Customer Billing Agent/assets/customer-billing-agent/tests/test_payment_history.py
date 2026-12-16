"""Tests for REQ-03: Payment History Query via Payment Advice MCP tool."""
import json
from pathlib import Path

import pytest

AGENT_ROOT = Path(__file__).parent.parent
MOCK_PATH = AGENT_ROOT / "mcp-mock.json"


@pytest.fixture
def mock_data():
    with open(MOCK_PATH) as f:
        return json.load(f)


@pytest.fixture
def payment_tools(mock_data):
    return mock_data["servers"]["sap-s4-payment-advice"]["tools"]


def test_payment_advice_server_exists(mock_data):
    """Payment Advice MCP server must be present in mock config."""
    assert "sap-s4-payment-advice" in mock_data["servers"]


def test_list_payment_advice_tool_exists(payment_tools):
    """list_paymentadvice_for_sap_self tool must exist."""
    assert "list_paymentadvice_for_sap_self" in payment_tools


def test_get_payment_advice_tool_exists(payment_tools):
    """get_paymentadvice_for_sap_self tool must exist."""
    assert "get_paymentadvice_for_sap_self" in payment_tools


def test_list_payment_advice_item_tool_exists(payment_tools):
    """list_paymentadviceitem_for_sap_self tool must exist for line items."""
    assert "list_paymentadviceitem_for_sap_self" in payment_tools


def test_payment_advice_mock_has_results(payment_tools):
    """list_paymentadvice mock response must have results array."""
    tool = payment_tools["list_paymentadvice_for_sap_self"]
    assert "results" in tool["mock_response"]
    assert len(tool["mock_response"]["results"]) >= 1


def test_payment_advice_input_schema_valid(payment_tools):
    """Payment advice tools must have valid input schemas."""
    tool = payment_tools["list_paymentadvice_for_sap_self"]
    schema = tool["input_schema"]
    assert schema["type"] == "object"
    assert "properties" in schema


def test_system_prompt_mentions_payment(add_agent_to_path):
    """System prompt must reference payment history queries."""
    from agent import get_system_prompt
    prompt = get_system_prompt()
    assert "payment" in prompt.lower()
