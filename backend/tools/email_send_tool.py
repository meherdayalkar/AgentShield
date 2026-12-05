"""Mock email-sending tool for AgentShield Milestone 2."""


def send_email(recipient: str, subject: str, body: str) -> dict[str, str]:
    """Simulate sending an email without connecting to any external mail service.

    Args:
        recipient: Email address or identifier of the intended recipient.
        subject: Subject line of the email.
        body: Body text of the email.

    Returns:
        A dictionary summarizing the simulated send operation with keys
        `status`, `recipient`, `subject`, and `message`.

    Raises:
        ValueError: If `recipient`, `subject`, or `body` is empty or
            contains only whitespace.
    """
    normalized_recipient = recipient.strip()
    normalized_subject = subject.strip()
    normalized_body = body.strip()

    if not normalized_recipient:
        raise ValueError("recipient must not be empty.")
    if not normalized_subject:
        raise ValueError("subject must not be empty.")
    if not normalized_body:
        raise ValueError("body must not be empty.")

    return {
        "status": "simulated",
        "recipient": normalized_recipient,
        "subject": normalized_subject,
        "message": (
            f"Simulated email to '{normalized_recipient}' with subject "
            f"'{normalized_subject}'. No real email was sent."
        ),
    }
