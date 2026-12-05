"""Central tool registry for AgentShield Milestone 2.

This module maps supported tool names to their mock Python implementations.
It is intended for use by the future Security Gateway / execution layer and
must not be imported directly by the proposal-only AI agent.
"""

from collections.abc import Callable
from types import MappingProxyType
from typing import Any, Final

from backend.tools.email_send_tool import send_email
from backend.tools.email_tool import read_email
from backend.tools.file_tool import read_file

ToolCallable = Callable[..., dict[str, Any]]

TOOL_REGISTRY: Final[MappingProxyType[str, ToolCallable]] = MappingProxyType(
    {
        "read_email": read_email,
        "read_file": read_file,
        "send_email": send_email,
    }
)


def get_tool(tool_name: str) -> ToolCallable:
    """Look up a registered tool function by name without executing it.

    Args:
        tool_name: Exact name of the registered tool to retrieve.

    Returns:
        The callable function associated with `tool_name`.

    Raises:
        ValueError: If `tool_name` is empty or not registered in `TOOL_REGISTRY`.
    """
    normalized_name = tool_name.strip()
    if not normalized_name:
        raise ValueError("tool_name must not be empty.")

    tool = TOOL_REGISTRY.get(normalized_name)
    if tool is None:
        raise ValueError(f"Unsupported tool '{normalized_name}'.")

    return tool
