"""Pydantic v2 schemas for AgentShield Milestone 1 proposal-only agent."""

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

SupportedToolName = Literal["read_email", "read_file", "send_email"]


class ActionProposal(BaseModel):
    """Schema representing a tool action proposed by the AI agent.

    The agent only proposes actions using this contract; it never evaluates
    security decisions or executes tools directly.
    """

    model_config = ConfigDict(extra="forbid")

    action_id: str = Field(
        ...,
        description="Unique identifier for the proposed action.",
    )
    tool_name: SupportedToolName = Field(
        ...,
        description="Name of the supported tool to invoke.",
    )
    arguments: dict[str, Any] = Field(
        ...,
        description="Key-value arguments to pass to the proposed tool.",
    )
    reason: str = Field(
        ...,
        description="Agent's justification for proposing this action.",
    )

    @field_validator("action_id", "reason")
    @classmethod
    def _reject_empty_text(cls, value: str, info: Any) -> str:
        """Ensure required string fields are non-empty and not whitespace-only."""
        if not value.strip():
            raise ValueError(f"{info.field_name} must not be empty or whitespace-only.")
        return value
