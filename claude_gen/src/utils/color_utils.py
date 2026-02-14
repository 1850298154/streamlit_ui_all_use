"""Color coding utilities for agents and events.

This module provides functions for getting appropriate colors
based on agent status, agent type, and event type.
"""

from typing import Optional

from ..models.common import AgentStatus, AgentType, EventType


# Agent status colors
STATUS_COLORS = {
    AgentStatus.IDLE: "#E0E0E0",      # Light gray
    AgentStatus.RUNNING: "#4CAF50",    # Green
    AgentStatus.PAUSED: "#FF9800",     # Orange
    AgentStatus.ERROR: "#F44336",      # Red
    AgentStatus.COMPLETED: "#2196F3",  # Blue
}

# Agent type colors (for borders/accents)
TYPE_COLORS = {
    AgentType.ORCHESTRATOR: "#FF6B6B",    # Red
    AgentType.SUPERVISOR: "#4ECDC4",      # Teal
    AgentType.WORKER: "#45B7D1",          # Blue
    AgentType.RESEARCHER: "#96CEB4",      # Green
    AgentType.CODER: "#FFEAA7",           # Yellow
}

# Event type colors
EVENT_COLORS = {
    EventType.AGENT_START: "#4CAF50",     # Green
    EventType.AGENT_END: "#2196F3",       # Blue
    EventType.LLM_CALL: "#9C27B0",        # Purple
    EventType.LLM_RESPONSE: "#673AB7",    # Deep Purple
    EventType.TOOL_CALL: "#FF9800",       # Orange
    EventType.TOOL_RESULT: "#FF5722",      # Deep Orange
    EventType.ERROR: "#F44336",            # Red
    EventType.INFO: "#607D8B",            # Blue Gray
}


def get_status_color(status: AgentStatus) -> str:
    """Get color for an agent status.

    Args:
        status: The agent status.

    Returns:
        Hex color code for the status.
    """
    return STATUS_COLORS.get(status, "#E0E0E0")


def get_agent_type_color(agent_type: AgentType) -> str:
    """Get color for an agent type.

    Args:
        agent_type: The agent type.

    Returns:
        Hex color code for the agent type.
    """
    return TYPE_COLORS.get(agent_type, "#95A5A6")


def get_event_color(event_type: EventType) -> str:
    """Get color for an event type.

    Args:
        event_type: The event type.

    Returns:
        Hex color code for the event type.
    """
    return EVENT_COLORS.get(event_type, "#607D8B")


def get_status_color_with_alpha(status: AgentStatus, alpha: float = 1.0) -> str:
    """Get color for an agent status with alpha transparency.

    Args:
        status: The agent status.
        alpha: Alpha value (0.0 to 1.0).

    Returns:
        RGBA color code for the status.
    """
    hex_color = get_status_color(status)
    return _add_alpha_to_hex(hex_color, alpha)


def _add_alpha_to_hex(hex_color: str, alpha: float) -> str:
    """Add alpha transparency to a hex color.

    Args:
        hex_color: Hex color code (e.g., "#FF0000").
        alpha: Alpha value (0.0 to 1.0).

    Returns:
        RGBA color code (e.g., "rgba(255, 0, 0, 0.5)").
    """
    # Remove '#' if present
    hex_color = hex_color.lstrip("#")

    # Parse RGB values
    if len(hex_color) == 3:
        # Short form like #FFF
        r = int(hex_color[0] * 2, 16)
        g = int(hex_color[1] * 2, 16)
        b = int(hex_color[2] * 2, 16)
    else:
        # Full form like #FFFFFF
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)

    return f"rgba({r}, {g}, {b}, {alpha})"


def get_status_badge_style(status: AgentStatus) -> dict:
    """Get badge style for displaying agent status.

    Args:
        status: The agent status.

    Returns:
        Dictionary with style attributes.
    """
    return {
        "backgroundColor": get_status_color(status),
        "color": "#FFFFFF" if status != AgentStatus.IDLE else "#000000",
        "borderRadius": "4px",
        "padding": "2px 8px",
        "fontSize": "12px",
        "fontWeight": "bold",
    }
