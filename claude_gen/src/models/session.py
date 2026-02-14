"""Session log and event data models."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional, Any

from .common import EventType, TimestampMixin


@dataclass
class Event(TimestampMixin):
    """Represents a single event in a session log.

    Events can be LLM calls, tool invocations, errors, or other
    significant moments in an agent's execution.
    """

    id: str
    type: EventType
    timestamp: datetime
    content: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    # For LLM events
    model: Optional[str] = None
    prompt_tokens: Optional[int] = None
    completion_tokens: Optional[int] = None

    # For tool events
    tool_name: Optional[str] = None
    tool_args: Optional[Dict[str, Any]] = None
    tool_result: Optional[Any] = None

    # For error events
    error_type: Optional[str] = None
    error_traceback: Optional[str] = None

    @property
    def total_tokens(self) -> int:
        """Return the total tokens for this event (LLM events only)."""
        total = 0
        if self.prompt_tokens:
            total += self.prompt_tokens
        if self.completion_tokens:
            total += self.completion_tokens
        return total

    def is_llm_event(self) -> bool:
        """Check if this is an LLM-related event."""
        return self.type in (EventType.LLM_CALL, EventType.LLM_RESPONSE)

    def is_tool_event(self) -> bool:
        """Check if this is a tool-related event."""
        return self.type in (EventType.TOOL_CALL, EventType.TOOL_RESULT)

    def is_error_event(self) -> bool:
        """Check if this is an error event."""
        return self.type == EventType.ERROR

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Event":
        """Create an Event instance from a dictionary."""
        # Parse timestamp
        timestamp = datetime.fromisoformat(data["timestamp"]) if "timestamp" in data else datetime.now()

        return cls(
            id=data["id"],
            type=EventType(data["type"]),
            timestamp=timestamp,
            content=data["content"],
            metadata=data.get("metadata", {}),
            model=data.get("model"),
            prompt_tokens=data.get("prompt_tokens"),
            completion_tokens=data.get("completion_tokens"),
            tool_name=data.get("tool_name"),
            tool_args=data.get("tool_args"),
            tool_result=data.get("tool_result"),
            error_type=data.get("error_type"),
            error_traceback=data.get("error_traceback"),
        )

    def to_dict(self) -> Dict[str, Any]:
        """Convert Event to dictionary for JSON serialization."""
        return {
            "id": self.id,
            "type": self.type.value,
            "timestamp": self.timestamp.isoformat(),
            "content": self.content,
            "metadata": self.metadata,
            "model": self.model,
            "prompt_tokens": self.prompt_tokens,
            "completion_tokens": self.completion_tokens,
            "tool_name": self.tool_name,
            "tool_args": self.tool_args,
            "tool_result": self.tool_result,
            "error_type": self.error_type,
            "error_traceback": self.error_traceback,
        }


@dataclass
class SessionLog:
    """Represents a complete session log for an agent.

    A session contains all events that occurred during an agent's
    execution, including LLM calls, tool invocations, and errors.
    """

    agent_id: str
    session_id: str
    events: List[Event] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    started_at: datetime = field(default_factory=datetime.now)
    ended_at: Optional[datetime] = None
    status: str = "active"  # active, completed, error

    def add_event(self, event: Event) -> None:
        """Add an event to the session."""
        self.events.append(event)

    def get_events_by_type(self, event_type: EventType) -> List[Event]:
        """Filter events by type."""
        return [e for e in self.events if e.type == event_type]

    def get_events_after(self, timestamp: datetime) -> List[Event]:
        """Get events after a specific timestamp."""
        return [e for e in self.events if e.timestamp > timestamp]

    def get_events_before(self, timestamp: datetime) -> List[Event]:
        """Get events before a specific timestamp."""
        return [e for e in self.events if e.timestamp < timestamp]

    def get_events_between(self, start: datetime, end: datetime) -> List[Event]:
        """Get events between two timestamps."""
        return [e for e in self.events if start <= e.timestamp <= end]

    @property
    def total_tokens(self) -> int:
        """Calculate total tokens used in LLM calls."""
        total = 0
        for event in self.events:
            total += event.total_tokens
        return total

    @property
    def prompt_tokens(self) -> int:
        """Calculate total prompt tokens."""
        return sum(e.prompt_tokens or 0 for e in self.events)

    @property
    def completion_tokens(self) -> int:
        """Calculate total completion tokens."""
        return sum(e.completion_tokens or 0 for e in self.events)

    @property
    def llm_call_count(self) -> int:
        """Count the number of LLM calls."""
        return len(self.get_events_by_type(EventType.LLM_CALL))

    @property
    def tool_call_count(self) -> int:
        """Count the number of tool calls."""
        return len(self.get_events_by_type(EventType.TOOL_CALL))

    @property
    def error_count(self) -> int:
        """Count the number of errors."""
        return len(self.get_events_by_type(EventType.ERROR))

    @property
    def event_count(self) -> int:
        """Return the total number of events."""
        return len(self.events)

    @property
    def duration_seconds(self) -> Optional[float]:
        """Return the session duration in seconds."""
        if self.ended_at:
            return (self.ended_at - self.started_at).total_seconds()
        return None

    def complete(self) -> None:
        """Mark the session as completed."""
        self.status = "completed"
        self.ended_at = datetime.now()

    def mark_error(self) -> None:
        """Mark the session as having an error."""
        self.status = "error"
        if not self.ended_at:
            self.ended_at = datetime.now()

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SessionLog":
        """Create a SessionLog from a dictionary (JSON structure)."""
        # Parse events
        events = [Event.from_dict(e_data) for e_data in data.get("events", [])]

        # Parse timestamps
        started_at = datetime.fromisoformat(data["started_at"]) if "started_at" in data else datetime.now()
        ended_at = datetime.fromisoformat(data["ended_at"]) if data.get("ended_at") else None

        return cls(
            agent_id=data["agent_id"],
            session_id=data["session_id"],
            events=events,
            metadata=data.get("metadata", {}),
            started_at=started_at,
            ended_at=ended_at,
            status=data.get("status", "active"),
        )

    def to_dict(self) -> Dict[str, Any]:
        """Convert SessionLog to dictionary for JSON serialization."""
        return {
            "agent_id": self.agent_id,
            "session_id": self.session_id,
            "events": [event.to_dict() for event in self.events],
            "metadata": self.metadata,
            "started_at": self.started_at.isoformat(),
            "ended_at": self.ended_at.isoformat() if self.ended_at else None,
            "status": self.status,
        }
