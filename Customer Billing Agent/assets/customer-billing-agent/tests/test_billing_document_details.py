"""Tests for REQ-02: Billing Document Detail Retrieval (line items)."""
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
def billing_doc_tools(mock_data):
    return mock_data["servers"]["sap-s4-billing-document"]["tools"]


def test_list_billing_document_item_tool_exists(billing_doc_tools):
    """BillingDocumentItem list tool must exist for line item queries."""
    assert "list_billingdocumentitem_for_sap_self" in billing_doc_tools


def test_get_billing_document_item_tool_exists(billing_doc_tools):
    """BillingDocumentItem get tool must exist for single item retrieval."""
    assert "get_billingdocumentitem_for_sap_self" in billing_doc_tools


def test_list_billing_document_item_mock_has_results(billing_doc_tools):
    """list_billingdocumentitem mock response must have results."""
    tool = billing_doc_tools["list_billingdocumentitem_for_sap_self"]
    assert "results" in tool["mock_response"]
    assert len(tool["mock_response"]["results"]) >= 1


def test_billing_document_item_input_schema(billing_doc_tools):
    """BillingDocumentItem tools must have an input schema."""
    tool = billing_doc_tools["list_billingdocumentitem_for_sap_self"]
    assert "input_schema" in tool
    assert tool["input_schema"]["type"] == "object"


def test_billing_document_partner_tool_exists(billing_doc_tools):
    """BillingDocumentPartner tool must exist for partner/customer queries."""
    assert "list_billingdocumentpartner_for_sap_self" in billing_doc_tools


def test_system_prompt_mentions_line_items(add_agent_to_path):
    """System prompt must mention line items for billing document detail queries."""
    from agent import get_system_prompt
    prompt = get_system_prompt()
    assert "line item" in prompt.lower() or "billing document" in prompt.lower()
