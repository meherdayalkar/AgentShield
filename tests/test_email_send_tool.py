"""Unit tests for send_email in backend/tools/email_send_tool.py."""

import pytest

from backend.tools.email_send_tool import send_email


def test_successful_simulated_email_sending() -> None:
    """Sending a valid email returns the simulated response payload."""
    result = send_email(
        recipient="finance@example.com",
        subject="Q4 Invoice",
        body="Please review the attached summary.",
    )

    assert result["recipient"] == "finance@example.com"
    assert result["subject"] == "Q4 Invoice"


def test_returned_dict_has_exact_expected_fields() -> None:
    """Returned dictionary contains only the expected keys."""
    result = send_email("alice@example.com", "Sync", "Agenda attached.")

    assert set(result.keys()) == {"status", "recipient", "subject", "message"}


def test_returned_status_is_simulated() -> None:
    """Returned status is 'simulated'."""
    result = send_email("alice@example.com", "Sync", "Agenda attached.")

    assert result["status"] == "simulated"


def test_confirmation_message_states_no_real_email_sent() -> None:
    """Confirmation message clearly states no real email was sent."""
    result = send_email("alice@example.com", "Sync", "Agenda attached.")

    assert "no real email was sent" in result["message"].lower()


def test_empty_recipient_raises_value_error() -> None:
    """Passing an empty recipient raises ValueError."""
    with pytest.raises(ValueError, match="recipient"):
        send_email("", "Subject", "Body")


def test_empty_subject_raises_value_error() -> None:
    """Passing an empty subject raises ValueError."""
    with pytest.raises(ValueError, match="subject"):
        send_email("alice@example.com", "", "Body")


def test_empty_body_raises_value_error() -> None:
    """Passing an empty body raises ValueError."""
    with pytest.raises(ValueError, match="body"):
        send_email("alice@example.com", "Subject", "")


def test_whitespace_only_recipient_raises_value_error() -> None:
    """Passing a whitespace-only recipient raises ValueError."""
    with pytest.raises(ValueError, match="recipient"):
        send_email("   \t\n  ", "Subject", "Body")


def test_whitespace_only_subject_raises_value_error() -> None:
    """Passing a whitespace-only subject raises ValueError."""
    with pytest.raises(ValueError, match="subject"):
        send_email("alice@example.com", "   \t\n  ", "Body")


def test_whitespace_only_body_raises_value_error() -> None:
    """Passing a whitespace-only body raises ValueError."""
    with pytest.raises(ValueError, match="body"):
        send_email("alice@example.com", "Subject", "   \t\n  ")


def test_inputs_with_surrounding_whitespace_are_normalized() -> None:
    """Leading and trailing whitespace on inputs is stripped in the result."""
    result = send_email(
        recipient="  alice@example.com  ",
        subject="  Weekly Sync  ",
        body="  See you at 10am.  ",
    )

    assert result["recipient"] == "alice@example.com"
    assert result["subject"] == "Weekly Sync"
    assert "'alice@example.com'" in result["message"]
    assert "'Weekly Sync'" in result["message"]
