"""Formatting utilities for displaying data.

This module provides functions for formatting various types of data
for display in the UI.
"""

import json
from datetime import datetime
from typing import Any, Optional

from ..models.session import Event


def format_timestamp(dt: datetime) -> str:
    """Format a datetime for display.

    Args:
        dt: The datetime to format.

    Returns:
        Formatted timestamp string.
    """
    return dt.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]


def format_event_content(event: Event) -> str:
    """Format event content for display.

    Args:
        event: The event to format.

    Returns:
        Formatted content as a string.
    """
    content = event.content

    # Handle tool call events
    if event.is_tool_event() and event.tool_args:
        args_str = json.dumps(event.tool_args, indent=2, default=str)
        content = f"{content}\n\n**Arguments:**\n```json\n{args_str}\n```"

    # Handle tool result events
    if event.type.value == "tool_result" and event.tool_result:
        result_str = json.dumps(event.tool_result, indent=2, default=str)
        content = f"{content}\n\n**Result:**\n```json\n{result_str}\n```"

    # Handle error events
    if event.is_error_event() and event.error_traceback:
        content = f"{content}\n\n**Traceback:**\n```\n{event.error_traceback}\n```"

    return content


def format_tool_args(args: dict, indent: int = 2) -> str:
    """Format tool arguments for display.

    Args:
        args: Tool arguments dictionary.
        indent: Indentation level for JSON formatting.

    Returns:
        Formatted JSON string.
    """
    return json.dumps(args, indent=indent, default=str)


def format_duration(seconds: Optional[float]) -> str:
    """Format duration in seconds to a human-readable string.

    Args:
        seconds: Duration in seconds.

    Returns:
        Human-readable duration string.
    """
    if seconds is None:
        return "N/A"

    if seconds < 1:
        return f"{seconds * 1000:.0f}ms"
    elif seconds < 60:
        return f"{seconds:.1f}s"
    elif seconds < 3600:
        minutes = seconds / 60
        return f"{minutes:.1f}m"
    else:
        hours = seconds / 3600
        return f"{hours:.1f}h"


def format_token_count(count: Optional[int]) -> str:
    """Format token count for display.

    Args:
        count: Token count.

    Returns:
        Formatted token count string.
    """
    if count is None:
        return "N/A"

    if count < 1000:
        return str(count)
    elif count < 1000000:
        return f"{count / 1000:.1f}K"
    else:
        return f"{count / 1000000:.1f}M"


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """Truncate text to a maximum length.

    Args:
        text: Text to truncate.
        max_length: Maximum length of the truncated text.
        suffix: Suffix to add if text is truncated.

    Returns:
        Truncated text.
    """
    if len(text) <= max_length:
        return text

    return text[: max_length - len(suffix)] + suffix


def format_json(obj: Any, indent: int = 2) -> str:
    """Format an object as JSON.

    Args:
        obj: Object to format.
        indent: Indentation level.

    Returns:
        Formatted JSON string.
    """
    return json.dumps(obj, indent=indent, default=str)


def escape_markdown(text: str) -> str:
    """Escape special markdown characters in text.

    Args:
        text: Text to escape.

    Returns:
        Escaped text safe for markdown rendering.
    """
    markdown_chars = ["*", "_", "[", "]", "(", ")", "`", "~", ">", "#", "+", "-", "=", "|", ".", "!"]

    for char in markdown_chars:
        text = text.replace(char, f"\\{char}")

    return text


def format_code_block(code: str, language: str = "") -> str:
    """Format a code block for markdown display.

    Args:
        code: Code to format.
        language: Programming language identifier.

    Returns:
        Formatted markdown code block.
    """
    if language:
        return f"```{language}\n{code}\n```"
    return f"```\n{code}\n```"


def format_inline_code(code: str) -> str:
    """Format inline code for markdown display.

    Args:
        code: Code to format.

    Returns:
        Formatted markdown inline code.
    """
    return f"`{code}`"
