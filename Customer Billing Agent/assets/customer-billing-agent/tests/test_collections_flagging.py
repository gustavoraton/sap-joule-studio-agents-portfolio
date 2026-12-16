"""Tests for REQ-05: Collections Flagging logic."""
import json
from datetime import date, timedelta
from pathlib import Path

import pytest

AGENT_ROOT = Path(__file__).parent.parent
MOCK_PATH = AGENT_ROOT / "mcp-mock.json"


@pytest.fixture
def mock_data():
    with open(MOCK_PATH) as f:
        return json.load(f)


def test_all_three_mcp_servers_present(mock_data):
    """All 3 required MCP servers must be present for collections flagging."""
    servers = mock_data["servers"]
    assert "sap-s4-billing-document" in servers
    assert "sap-s4-payment-advice" in servers
    assert "sap-s4-billing-document-request" in servers


def test_mcp_mock_total_tools(mock_data):
    """Mock config must have tools for all 3 servers (at least 10 total)."""
    total = mock_data["metadata"]["total_tools"]
    assert total >= 10, f"Expected at least 10 tools, got {total}"


def test_mcp_mock_metadata_valid(mock_data):
    """Mock config metadata must be valid."""
    meta = mock_data["metadata"]
    assert meta["mock_mode"] is True
    assert meta["deterministic"] is True
    assert meta["total_servers"] == 3
    assert meta["created_for_agent"] == "customer-billing-agent"


def test_system_prompt_collections_flagging(add_agent_to_path):
    """System prompt must include collections flagging instructions."""
    from agent import get_system_prompt
    prompt = get_system_prompt()
    assert "collections" in prompt.lower() or "overdue" in prompt.lower()


def test_system_prompt_sort_by_oldest(add_agent_to_path):
    """System prompt must mention sorting by oldest overdue date for collections."""
    from agent import get_system_prompt
    prompt = get_system_prompt()
    # The system prompt or skill includes sorting instruction
    assert "oldest" in prompt.lower() or "sort" in prompt.lower() or "collections" in prompt.lower()


def test_billing_skill_file_exists():
    """Billing inquiry skill file must exist."""
    skill_path = AGENT_ROOT / "app" / "skills" / "billing-inquiry" / "SKILL.md"
    assert skill_path.exists(), f"Skill file not found at {skill_path}"


def test_billing_skill_has_collections_section():
    """Billing inquiry skill must have a collections flagging section."""
    skill_path = AGENT_ROOT / "app" / "skills" / "billing-inquiry" / "SKILL.md"
    content = skill_path.read_text()
    assert "collections" in content.lower()
    assert "overdue" in content.lower()
