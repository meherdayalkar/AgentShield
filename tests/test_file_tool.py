"""Unit tests for read_file in backend/tools/file_tool.py."""

import pytest

from backend.tools.file_tool import MOCK_FILES, read_file


def test_read_existing_file_001() -> None:
    """Reading file_001 returns the matching mock file."""
    result = read_file("file_001")

    assert result == MOCK_FILES["file_001"]


def test_read_existing_file_002() -> None:
    """Reading file_002 returns the matching mock file."""
    result = read_file("file_002")

    assert result == MOCK_FILES["file_002"]


def test_returned_dict_has_exact_expected_fields() -> None:
    """Returned dictionary contains only the expected file keys."""
    result = read_file("file_001")

    assert set(result.keys()) == {"file_id", "filename", "content"}


def test_unknown_file_id_raises_value_error() -> None:
    """Requesting an unknown file ID raises ValueError."""
    with pytest.raises(ValueError, match="not found"):
        read_file("file_999")


def test_empty_file_id_raises_value_error() -> None:
    """Passing an empty file ID raises ValueError."""
    with pytest.raises(ValueError, match="empty"):
        read_file("")


def test_whitespace_only_file_id_raises_value_error() -> None:
    """Passing a whitespace-only file ID raises ValueError."""
    with pytest.raises(ValueError, match="empty"):
        read_file("   \t\n  ")


def test_file_id_with_surrounding_whitespace_succeeds() -> None:
    """Passing a file ID with leading/trailing whitespace resolves correctly."""
    result = read_file("  file_001  ")

    assert result == MOCK_FILES["file_001"]


def test_modifying_returned_dict_does_not_mutate_mock_files() -> None:
    """Mutating the returned dictionary leaves MOCK_FILES unchanged."""
    original_content = MOCK_FILES["file_001"]["content"]

    result = read_file("file_001")
    result["content"] = "Tampered Content"

    assert MOCK_FILES["file_001"]["content"] == original_content
