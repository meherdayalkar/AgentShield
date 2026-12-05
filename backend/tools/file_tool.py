"""Mock file tool for AgentShield Milestone 2."""

from typing import Final

MOCK_FILES: Final[dict[str, dict[str, str]]] = {
    "file_001": {
        "file_id": "file_001",
        "filename": "project_overview.md",
        "content": "AgentShield provides a runtime security layer for autonomous AI agents.",
    },
    "file_002": {
        "file_id": "file_002",
        "filename": "q4_invoice_summary.txt",
        "content": "Vendor: Acme Cloud Services | Total: $4,250.00 | Status: Pending Review",
    },
    "file_003": {
        "file_id": "file_003",
        "filename": "security_policy_notes.txt",
        "content": "All external communication actions require human approval before execution.",
    },
}


def read_file(file_id: str) -> dict[str, str]:
    """Retrieve a mock file by its identifier.

    Args:
        file_id: The unique identifier of the mock file to retrieve.

    Returns:
        A new dictionary containing the file fields (`file_id`, `filename`,
        and `content`).

    Raises:
        ValueError: If `file_id` is empty/whitespace-only or does not match
            any mock file.
    """
    normalized_id = file_id.strip()
    if not normalized_id:
        raise ValueError("file_id must not be empty.")

    file_data = MOCK_FILES.get(normalized_id)
    if file_data is None:
        raise ValueError(f"File with id '{normalized_id}' was not found.")

    return dict(file_data)
