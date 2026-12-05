"""Mock email tool for AgentShield Milestone 2."""

from typing import Final

MOCK_EMAILS: Final[dict[str, dict[str, str]]] = {
    "email_001": {
        "email_id": "email_001",
        "sender": "alice@example.com",
        "subject": "Weekly Project Sync",
        "body": "Hi team, please review the Milestone 2 notes before tomorrow's sync.",
    },
    "email_002": {
        "email_id": "email_002",
        "sender": "finance@example.com",
        "subject": "Q4 Vendor Invoice",
        "body": "Attached is the Q4 vendor invoice summary for your records.",
    },
    "email_003": {
        "email_id": "email_003",
        "sender": "alerts@example.com",
        "subject": "System Maintenance Notice",
        "body": "Scheduled maintenance will occur this Sunday from 02:00 to 04:00 UTC.",
    },
}


def read_email(email_id: str) -> dict[str, str]:
    """Retrieve a mock email by its identifier.

    Args:
        email_id: The unique identifier of the email to retrieve.

    Returns:
        A dictionary containing the email fields (`email_id`, `sender`,
        `subject`, and `body`).

    Raises:
        ValueError: If `email_id` is empty or does not match any mock email.
    """
    normalized_id = email_id.strip()
    if not normalized_id:
        raise ValueError("email_id must not be empty.")

    email = MOCK_EMAILS.get(normalized_id)
    if email is None:
        raise ValueError(f"Email with id '{normalized_id}' was not found.")

    return dict(email)
