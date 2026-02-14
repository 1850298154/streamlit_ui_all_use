"""Pytest configuration and shared fixtures."""

import json
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Dict

import pytest

from src.models.agent import Agent, AgentGraph, AgentStatus, AgentType
from src.models.session import Event, EventType, SessionLog


@pytest.fixture
def sample_agent() -> Agent:
    """Fixture providing a sample Agent instance."""
    return Agent(
        id="agent_test_001",
        name="Test Agent",
        type=AgentType.WORKER,
        status=AgentStatus.RUNNING,
        description="A test agent",
        parent_id=None,
        children_ids=["agent_test_002"],
        metadata={"test": True},
    )


@pytest.fixture
def sample_child_agent() -> Agent:
    """Fixture providing a sample child Agent instance."""
    return Agent(
        id="agent_test_002",
        name="Test Child Agent",
        type=AgentType.WORKER,
        status=AgentStatus.IDLE,
        description="A test child agent",
        parent_id="agent_test_001",
        children_ids=[],
        metadata={"test": True},
    )


@pytest.fixture
def sample_agent_graph(sample_agent: Agent, sample_child_agent: Agent) -> AgentGraph:
    """Fixture providing a sample AgentGraph instance."""
    graph = AgentGraph()
    graph.add_agent(sample_agent)
    graph.add_agent(sample_child_agent)
    return graph


@pytest.fixture
def sample_events() -> list[Event]:
    """Fixture providing sample Event instances."""
    base_time = datetime(2025, 2, 11, 10, 0, 0)

    return [
        Event(
            id="evt_001",
            type=EventType.AGENT_START,
            timestamp=base_time,
            content="Agent started",
        ),
        Event(
            id="evt_002",
            type=EventType.LLM_CALL,
            timestamp=base_time,
            content="Generate response",
            model="gpt-4o",
            prompt_tokens=100,
            completion_tokens=None,
        ),
        Event(
            id="evt_003",
            type=EventType.LLM_RESPONSE,
            timestamp=base_time,
            content="Here is the response",
            model="gpt-4o",
            prompt_tokens=None,
            completion_tokens=50,
        ),
        Event(
            id="evt_004",
            type=EventType.TOOL_CALL,
            timestamp=base_time,
            content="Call tool",
            tool_name="search",
            tool_args={"query": "test"},
        ),
        Event(
            id="evt_005",
            type=EventType.TOOL_RESULT,
            timestamp=base_time,
            content="Tool result",
            tool_name="search",
            tool_result={"count": 5},
        ),
        Event(
            id="evt_006",
            type=EventType.ERROR,
            timestamp=base_time,
            content="Error occurred",
            error_type="ValueError",
            error_traceback="Traceback...",
        ),
        Event(
            id="evt_007",
            type=EventType.AGENT_END,
            timestamp=base_time,
            content="Agent ended",
        ),
    ]


@pytest.fixture
def sample_session_log(sample_events: list[Event]) -> SessionLog:
    """Fixture providing a sample SessionLog instance."""
    session = SessionLog(
        agent_id="agent_test_001",
        session_id="session_test_001",
        events=sample_events,
        metadata={"test": True},
        started_at=datetime(2025, 2, 11, 10, 0, 0),
        status="active",
    )
    return session


@pytest.fixture
def temp_directory():
    """Fixture providing a temporary directory for file operations."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)


@pytest.fixture
def sample_agents_json() -> Dict:
    """Fixture providing sample agents JSON data."""
    return {
        "agents": {
            "agent_001": {
                "id": "agent_001",
                "name": "Orchestrator",
                "type": "orchestrator",
                "status": "running",
                "description": "Main coordinator",
                "parent_id": None,
                "children_ids": ["agent_002"],
                "metadata": {},
                "created_at": "2025-02-11T10:00:00",
                "updated_at": "2025-02-11T10:00:00",
            },
            "agent_002": {
                "id": "agent_002",
                "name": "Worker",
                "type": "worker",
                "status": "idle",
                "description": "Worker agent",
                "parent_id": "agent_001",
                "children_ids": [],
                "metadata": {},
                "created_at": "2025-02-11T10:00:00",
                "updated_at": "2025-02-11T10:00:00",
            },
        },
        "root_ids": ["agent_001"],
    }


@pytest.fixture
def sample_session_json() -> Dict:
    """Fixture providing sample session JSON data."""
    return {
        "agent_id": "agent_001",
        "session_id": "session_001",
        "events": [
            {
                "id": "evt_001",
                "type": "agent_start",
                "timestamp": "2025-02-11T10:00:00",
                "content": "Agent started",
                "metadata": {},
            },
            {
                "id": "evt_002",
                "type": "llm_call",
                "timestamp": "2025-02-11T10:00:05",
                "content": "Generate response",
                "model": "gpt-4o",
                "prompt_tokens": 100,
                "completion_tokens": None,
                "metadata": {},
            },
        ],
        "metadata": {},
        "started_at": "2025-02-11T10:00:00",
        "ended_at": None,
        "status": "active",
    }
