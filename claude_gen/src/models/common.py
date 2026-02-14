"""Common data types and mixins for the application."""

from abc import ABC, abstractmethod
from datetime import datetime
from enum import Enum
from typing import Any, Dict, Optional


class TimestampMixin:
    """Mixin for objects that have a timestamp."""

    @property
    def age_seconds(self) -> float:
        """Return age in seconds since timestamp."""
        if hasattr(self, "timestamp") and self.timestamp:
            return (datetime.now() - self.timestamp).total_seconds()
        return 0.0


# Agent-related enums
class AgentStatus(str, Enum):
    """Status of an agent."""

    IDLE = "idle"
    RUNNING = "running"
    PAUSED = "paused"
    ERROR = "error"
    COMPLETED = "completed"


class AgentType(str, Enum):
    """Type/category of an agent."""

    ORCHESTRATOR = "orchestrator"
    WORKER = "worker"
    SUPERVISOR = "supervisor"
    RESEARCHER = "researcher"
    CODER = "coder"


# Session-related enums
class EventType(str, Enum):
    """Type of event in a session log."""

    LLM_CALL = "llm_call"
    LLM_RESPONSE = "llm_response"
    TOOL_CALL = "tool_call"
    TOOL_RESULT = "tool_result"
    ERROR = "error"
    INFO = "info"
    AGENT_START = "agent_start"
    AGENT_END = "agent_end"


# Visualization mode enum
class VisualizationMode(str, Enum):
    """Available visualization modes for agent relationships."""

    GRAPHVIZ = "graphviz"
    AGRAPH = "agraph"
    PLOTLY = "plotly"


# Workspace view mode enum
class WorkspaceViewMode(str, Enum):
    """Available workspace view modes for session logs."""

    EXPANDER = "expander"
    CHAT = "chat"
    TABLE = "table"
    MARKDOWN = "markdown"
