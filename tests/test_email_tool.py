"""Unit tests for read_email in backend/tools/email_tool.py."""

import pytest

from backend.tools.email_tool import MOCK_EMAILS, read_email


def test_read_existing_email_001() -> None:
    """Reading email_001 returns the matching mock email."""
    result = read_email("email_001")

    assert result == MOCK_EMAILS["email_001"]


def test_read_existing_email_002() -> None:
    """Reading email_002 returns the matching mock email."""
    result = read_email("email_002")

    assert result == MOCK_EMAILS["email_002"]


def test_returned_dict_has_exact_expected_fields() -> None:
    """Returned dictionary contains only the expected email keys."""
    result = read_email("email_001")

    assert set(result.keys()) == {"email_id", "sender", "subject", "body"}


def test_unknown_email_id_raises_value_error() -> None:
    """Requesting an unknown email ID raises ValueError."""
    with pytest.raises(ValueError, match="not found"):
        read_email("email_999")


def test_empty_email_id_raises_value_error() -> None:
    """Passing an empty email ID raises ValueError."""
    with pytest.raises(ValueError, match="empty"):
        read_email("")


def test_whitespace_only_email_id_raises_value_error() -> None:
    """Passing a whitespace-only email ID raises ValueError."""
    with pytest.raises(ValueError, match="empty"):
        read_email("   \t\n  ")


def test_email_id_with_surrounding_whitespace_succeeds() -> None:
    """Passing an email ID with leading/trailing whitespace resolves correctly."""
    result = read_email("  email_001  ")

    assert result == MOCK_EMAILS["email_001"]


def test_modifying_returned_dict_does_not_mutate_mock_emails() -> None:
    """Mutating the returned dictionary leaves MOCK_EMAILS unchanged."""
    original_subject = MOCK_EMAILS["email_001"]["subject"]

    result = read_email("email_001")
    result["subject"] = "Tampered Subject"

    assert MOCK_EMAILS["email_001"]["subject"] == original_subject
