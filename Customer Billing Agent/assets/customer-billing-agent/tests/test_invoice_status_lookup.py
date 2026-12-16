"""Tests for REQ-01: Invoice Status Lookup via Billing Document MCP tool."""
import json
import os
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

import pytest


AGENT_ROOT = Path(__file__).parent.parent
MOCK_PATH = AGENT_ROOT / "mcp-mock.json"


@pytest.fixture
def mock_data():
    with open(MOCK_PATH) as f:
        return json.load(f)


@pytest.fixture
def billing_doc_tools(mock_data):
    """Extract billing document tools from mock config."""
    server = mock_data["servers"]["sap-s4-billing-document"]
    return server["tools"]


def test_billing_document_server_exists(mock_data):
    """Billing Document MCP server must be present in mock config."""
    assert "sap-s4-billing-document" in mock_data["servers"]


def test_list_billing_document_tool_exists(billing_doc_tools):
    """list_billingdocument_for_sap_self tool must exist."""
    assert "list_billingdocument_for_sap_self" in billing_doc_tools


def test_get_billing_document_tool_exists(billing_doc_tools):
    """get_billingdocument_for_sap_self tool must exist."""
    assert "get_billingdocument_for_sap_self" in billing_doc_tools


def test_list_billing_document_mock_response_has_results(billing_doc_tools):
    """list tool mock response must contain results array."""
    tool = billing_doc_tools["list_billingdocument_for_sap_self"]
    assert "results" in tool["mock_response"]
    assert isinstance(tool["mock_response"]["results"], list)
    assert len(tool["mock_response"]["results"]) >= 1


def test_get_billing_document_mock_response_is_object(billing_doc_tools):
    """get tool mock response must be a single object."""
    tool = billing_doc_tools["get_billingdocument_for_sap_self"]
    response = tool["mock_response"]
    assert isinstance(response, dict)


def test_invoice_status_query_system_prompt(add_agent_to_path):
    """System prompt must include billing document tool instructions."""
    from agent import get_system_prompt
    prompt = get_system_prompt()
    assert "billing document" in prompt.lower()
    assert "invoice" in prompt.lower()
    assert "read-only" in prompt.lower() or "READ-ONLY" in prompt


def test_invoice_status_no_fabrication_instruction(add_agent_to_path):
    """System prompt must instruct agent not to fabricate data."""
    from agent import get_system_prompt
    prompt = get_system_prompt()
    assert "Never fabricate" in prompt or "never fabricate" in prompt.lower()
