"""Tests for REQ-04: Overdue Balance and Aging Summary."""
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
def billing_doc_request_tools(mock_data):
    return mock_data["servers"]["sap-s4-billing-document-request"]["tools"]


def test_billing_document_request_server_exists(mock_data):
    """Billing Document Request MCP server must be present in mock config."""
    assert "sap-s4-billing-document-request" in mock_data["servers"]


def test_list_billing_document_request_tool_exists(billing_doc_request_tools):
    """list_billingdocumentrequest_for_sap_self tool must exist."""
    assert "list_billingdocumentrequest_for_sap_self" in billing_doc_request_tools


def test_get_billing_document_request_tool_exists(billing_doc_request_tools):
    """get_billingdocumentrequest_for_sap_self tool must exist."""
    assert "get_billingdocumentrequest_for_sap_self" in billing_doc_request_tools


def test_list_billing_document_request_has_results(billing_doc_request_tools):
    """list_billingdocumentrequest mock response must have results."""
    tool = billing_doc_request_tools["list_billingdocumentrequest_for_sap_self"]
    assert "results" in tool["mock_response"]
    assert len(tool["mock_response"]["results"]) >= 1


def test_billing_document_request_item_tool_exists(billing_doc_request_tools):
    """list_billingdocumentrequestitem_for_sap_self tool must exist."""
    assert "list_billingdocumentrequestitem_for_sap_self" in billing_doc_request_tools


def test_system_prompt_mentions_overdue(add_agent_to_path):
    """System prompt must mention overdue balance queries."""
    from agent import get_system_prompt
    prompt = get_system_prompt()
    assert "overdue" in prompt.lower()


def test_system_prompt_mentions_aging_fallback(add_agent_to_path):
    """System prompt must mention AR Open Items fallback for aging."""
    from agent import get_system_prompt
    prompt = get_system_prompt()
    assert "ar open items" in prompt.lower() or "limitation" in prompt.lower()
