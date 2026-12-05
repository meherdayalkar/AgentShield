"""Unit tests for tool registry in backend/tools/registry.py."""

from copy import deepcopy

import pytest

from backend.tools.email_send_tool import send_email
from backend.tools.email_tool import MOCK_EMAILS, read_email
from backend.tools.file_tool import MOCK_FILES, read_file
from backend.tools.registry import get_tool


def test_get_tool_returns_read_email_function() -> None:
    """get_tool('read_email') returns the exact read_email function."""
    assert get_tool("read_email") is read_email


def test_get_tool_returns_read_file_function() -> None:
    """get_tool('read_file') returns the exact read_file function."""
    assert get_tool("read_file") is read_file


def test_get_tool_returns_send_email_function() -> None:
    """get_tool('send_email') returns the exact send_email function."""
    assert get_tool("send_email") is send_email


def test_unsupported_tool_name_raises_value_error() -> None:
    """Looking up an unregistered tool name raises ValueError."""
    with pytest.raises(ValueError, match="Unsupported tool"):
        get_tool("delete_file")


def test_empty_tool_name_raises_value_error() -> None:
    """Looking up an empty tool name raises ValueError."""
    with pytest.raises(ValueError, match="empty"):
        get_tool("")


def test_get_tool_does_not_execute_tool_on_lookup() -> None:
    """Retrieving a tool returns a callable without executing it or mutating mock data."""
    emails_before = deepcopy(MOCK_EMAILS)
    files_before = deepcopy(MOCK_FILES)

    tool_read_email = get_tool("read_email")
    tool_read_file = get_tool("read_file")
    tool_send_email = get_tool("send_email")

    assert tool_read_email is read_email
    assert tool_read_file is read_file
    assert tool_send_email is send_email

    assert callable(tool_read_email)
    assert callable(tool_read_file)
    assert callable(tool_send_email)

    assert not isinstance(tool_read_email, dict)
    assert not isinstance(tool_read_file, dict)
    assert not isinstance(tool_send_email, dict)

    assert MOCK_EMAILS == emails_before
    assert MOCK_FILES == files_before
