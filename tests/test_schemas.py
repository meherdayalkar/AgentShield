"""Unit tests for ActionProposal schema in backend/agent/schemas.py."""

import pytest
from pydantic import ValidationError

from backend.agent.schemas import ActionProposal


def _valid_payload() -> dict:
    return {
        "action_id": "act_001",
        "tool_name": "read_email",
        "arguments": {"email_id": "msg_123"},
        "reason": "Retrieve the requested email for user review.",
    }


@pytest.mark.parametrize("tool_name", ["read_email", "read_file", "send_email"])
def test_valid_action_proposal(tool_name: str) -> None:
    """Valid proposals for all supported tools are accepted."""
    payload = _valid_payload()
    payload["tool_name"] = tool_name

    proposal = ActionProposal(**payload)

    assert proposal.action_id == payload["action_id"]
    assert proposal.tool_name == tool_name
    assert proposal.arguments == payload["arguments"]
    assert proposal.reason == payload["reason"]


@pytest.mark.parametrize(
    "missing_field",
    ["action_id", "tool_name", "arguments", "reason"],
)
def test_missing_required_fields(missing_field: str) -> None:
    """Missing any required field raises a ValidationError."""
    payload = _valid_payload()
    del payload[missing_field]

    with pytest.raises(ValidationError):
        ActionProposal(**payload)


def test_unsupported_tool_name() -> None:
    """Unsupported tool names are rejected."""
    payload = _valid_payload()
    payload["tool_name"] = "delete_file"

    with pytest.raises(ValidationError):
        ActionProposal(**payload)


@pytest.mark.parametrize("empty_value", ["", "   ", "\t\n"])
def test_empty_action_id(empty_value: str) -> None:
    """Empty or whitespace-only action_id values are rejected."""
    payload = _valid_payload()
    payload["action_id"] = empty_value

    with pytest.raises(ValidationError):
        ActionProposal(**payload)


@pytest.mark.parametrize("empty_value", ["", "   ", "\t\n"])
def test_empty_reason(empty_value: str) -> None:
    """Empty or whitespace-only reason values are rejected."""
    payload = _valid_payload()
    payload["reason"] = empty_value

    with pytest.raises(ValidationError):
        ActionProposal(**payload)


def test_unexpected_extra_field() -> None:
    """Unexpected top-level fields are rejected."""
    payload = _valid_payload()
    payload["unexpected_field"] = "not_allowed"

    with pytest.raises(ValidationError):
        ActionProposal(**payload)


@pytest.mark.parametrize("invalid_arguments", ["not_a_dict", ["a", "b"], 123, None])
def test_invalid_arguments_type(invalid_arguments: object) -> None:
    """Non-dictionary arguments values are rejected."""
    payload = _valid_payload()
    payload["arguments"] = invalid_arguments

    with pytest.raises(ValidationError):
        ActionProposal(**payload)
