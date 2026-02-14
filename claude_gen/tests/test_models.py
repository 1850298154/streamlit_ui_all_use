"""Tests for data models."""

from datetime import datetime

from src.models.agent import Agent, AgentGraph, AgentStatus, AgentType
from src.models.session import Event, EventType, SessionLog
from src.models.common import VisualizationMode, WorkspaceViewMode


class TestAgent:
    """Tests for the Agent class."""

    def test_agent_creation(self):
        """Test creating an Agent instance."""
        agent = Agent(
            id="test_001",
            name="Test Agent",
            type=AgentType.WORKER,
            status=AgentStatus.RUNNING,
            description="A test agent",
        )
        assert agent.id == "test_001"
        assert agent.name == "Test Agent"
        assert agent.type == AgentType.WORKER
        assert agent.status == AgentStatus.RUNNING
        assert agent.description == "A test agent"

    def test_agent_is_leaf(self):
        """Test is_leaf property."""
        agent_no_children = Agent(
            id="test_001",
            name="Test",
            type=AgentType.WORKER,
            status=AgentStatus.IDLE,
            children_ids=[],
        )
        assert agent_no_children.is_leaf is True

        agent_with_children = Agent(
            id="test_002",
            name="Test",
            type=AgentType.WORKER,
            status=AgentStatus.IDLE,
            children_ids=["child_001"],
        )
        assert agent_with_children.is_leaf is False

    def test_agent_is_root(self):
        """Test is_root property."""
        agent_root = Agent(
            id="test_001",
            name="Test",
            type=AgentType.WORKER,
            status=AgentStatus.IDLE,
            parent_id=None,
        )
        assert agent_root.is_root is True

        agent_child = Agent(
            id="test_002",
            name="Test",
            type=AgentType.WORKER,
            status=AgentStatus.IDLE,
            parent_id="parent_001",
        )
        assert agent_child.is_root is False

    def test_agent_update_status(self):
        """Test updating agent status."""
        agent = Agent(
            id="test_001",
            name="Test",
            type=AgentType.WORKER,
            status=AgentStatus.IDLE,
        )
        old_updated = agent.updated_at
        agent.update_status(AgentStatus.RUNNING)
        assert agent.status == AgentStatus.RUNNING
        assert agent.updated_at >= old_updated

    def test_agent_add_child(self):
        """Test adding a child agent."""
        agent = Agent(
            id="test_001",
            name="Test",
            type=AgentType.WORKER,
            status=AgentStatus.IDLE,
            children_ids=[],
        )
        agent.add_child("child_001")
        assert "child_001" in agent.children_ids
        agent.add_child("child_001")  # Should not duplicate
        assert agent.children_ids.count("child_001") == 1

    def test_agent_remove_child(self):
        """Test removing a child agent."""
        agent = Agent(
            id="test_001",
            name="Test",
            type=AgentType.WORKER,
            status=AgentStatus.IDLE,
            children_ids=["child_001", "child_002"],
        )
        agent.remove_child("child_001")
        assert "child_001" not in agent.children_ids
        assert "child_002" in agent.children_ids

    def test_agent_to_dict(self):
        """Test converting Agent to dictionary."""
        agent = Agent(
            id="test_001",
            name="Test",
            type=AgentType.WORKER,
            status=AgentStatus.RUNNING,
        )
        data = agent.to_dict()
        assert data["id"] == "test_001"
        assert data["name"] == "Test"
        assert data["type"] == "worker"
        assert data["status"] == "running"
        # Check that created_at and updated_at are ISO format timestamps
        assert "T" in data["created_at"]  # ISO format contains 'T'
        assert "T" in data["updated_at"]

    def test_agent_from_dict(self):
        """Test creating Agent from dictionary."""
        data = {
            "id": "test_001",
            "name": "Test",
            "type": "worker",
            "status": "running",
            "description": "A test",
            "parent_id": None,
            "children_ids": [],
            "metadata": {},
            "created_at": "2025-02-11T10:00:00",
            "updated_at": "2025-02-11T10:00:00",
        }
        agent = Agent.from_dict(data)
        assert agent.id == "test_001"
        assert agent.name == "Test"
        assert agent.type == AgentType.WORKER
        assert agent.status == AgentStatus.RUNNING


class TestAgentGraph:
    """Tests for the AgentGraph class."""

    def test_add_agent(self, sample_agent):
        """Test adding an agent to the graph."""
        graph = AgentGraph()
        assert len(graph.agents) == 0
        graph.add_agent(sample_agent)
        assert len(graph.agents) == 1
        assert sample_agent.id in graph.agents

    def test_get_agent(self, sample_agent):
        """Test getting an agent by ID."""
        graph = AgentGraph()
        graph.add_agent(sample_agent)
        retrieved = graph.get_agent(sample_agent.id)
        assert retrieved is sample_agent
        assert retrieved.id == sample_agent.id

    def test_get_agent_not_found(self):
        """Test getting a non-existent agent."""
        graph = AgentGraph()
        agent = graph.get_agent("nonexistent")
        assert agent is None

    def test_get_children(self, sample_agent, sample_child_agent):
        """Test getting children of an agent."""
        graph = AgentGraph()
        graph.add_agent(sample_agent)
        graph.add_agent(sample_child_agent)

        children = graph.get_children(sample_agent.id)
        assert len(children) == 1
        assert children[0].id == sample_child_agent.id

    def test_get_parents(self, sample_agent, sample_child_agent):
        """Test getting parents of an agent."""
        graph = AgentGraph()
        graph.add_agent(sample_agent)
        graph.add_agent(sample_child_agent)

        parents = graph.get_parents(sample_child_agent.id)
        assert len(parents) == 1
        assert parents[0].id == sample_agent.id

    def test_get_all_descendants(self):
        """Test getting all descendants of an agent."""
        graph = AgentGraph()
        root = Agent(id="root", name="Root", type=AgentType.WORKER, status=AgentStatus.IDLE, children_ids=["child1", "child2"])
        child1 = Agent(id="child1", name="Child1", type=AgentType.WORKER, status=AgentStatus.IDLE, parent_id="root", children_ids=["grandchild1"])
        child2 = Agent(id="child2", name="Child2", type=AgentType.WORKER, status=AgentStatus.IDLE, parent_id="root", children_ids=[])
        grandchild1 = Agent(id="grandchild1", name="Grandchild", type=AgentType.WORKER, status=AgentStatus.IDLE, parent_id="child1", children_ids=[])

        graph.add_agent(root)
        graph.add_agent(child1)
        graph.add_agent(child2)
        graph.add_agent(grandchild1)

        descendants = graph.get_all_descendants("root")
        descendant_ids = [a.id for a in descendants]
        assert len(descendants) == 3
        assert "child1" in descendant_ids
        assert "child2" in descendant_ids
        assert "grandchild1" in descendant_ids

    def test_agent_count(self, sample_agent):
        """Test agent count property."""
        graph = AgentGraph()
        assert graph.agent_count == 0
        graph.add_agent(sample_agent)
        assert graph.agent_count == 1

    def test_to_dict_and_from_dict(self, sample_agent_graph):
        """Test converting graph to/from dictionary."""
        data = sample_agent_graph.to_dict()
        assert "agents" in data
        assert "root_ids" in data
        assert len(data["agents"]) == 2

        graph2 = AgentGraph.from_dict(data)
        assert graph2.agent_count == sample_agent_graph.agent_count


class TestEvent:
    """Tests for the Event class."""

    def test_event_creation(self):
        """Test creating an Event instance."""
        event = Event(
            id="evt_001",
            type=EventType.INFO,
            timestamp=datetime(2025, 2, 11, 10, 0, 0),
            content="Test event",
        )
        assert event.id == "evt_001"
        assert event.type == EventType.INFO
        assert event.content == "Test event"

    def test_event_total_tokens(self):
        """Test total_tokens property."""
        event = Event(
            id="evt_001",
            type=EventType.LLM_RESPONSE,
            timestamp=datetime.now(),
            content="Response",
            prompt_tokens=100,
            completion_tokens=50,
        )
        assert event.total_tokens == 150

    def test_event_is_llm_event(self):
        """Test is_llm_event property."""
        llm_call = Event(id="evt_001", type=EventType.LLM_CALL, timestamp=datetime.now(), content="")
        llm_response = Event(id="evt_002", type=EventType.LLM_RESPONSE, timestamp=datetime.now(), content="")
        tool_call = Event(id="evt_003", type=EventType.TOOL_CALL, timestamp=datetime.now(), content="")

        assert llm_call.is_llm_event() is True
        assert llm_response.is_llm_event() is True
        assert tool_call.is_llm_event() is False

    def test_event_is_tool_event(self):
        """Test is_tool_event property."""
        tool_call = Event(id="evt_001", type=EventType.TOOL_CALL, timestamp=datetime.now(), content="")
        tool_result = Event(id="evt_002", type=EventType.TOOL_RESULT, timestamp=datetime.now(), content="")
        info = Event(id="evt_003", type=EventType.INFO, timestamp=datetime.now(), content="")

        assert tool_call.is_tool_event() is True
        assert tool_result.is_tool_event() is True
        assert info.is_tool_event() is False

    def test_event_is_error_event(self):
        """Test is_error_event property."""
        error = Event(id="evt_001", type=EventType.ERROR, timestamp=datetime.now(), content="")
        info = Event(id="evt_002", type=EventType.INFO, timestamp=datetime.now(), content="")

        assert error.is_error_event() is True
        assert info.is_error_event() is False


class TestSessionLog:
    """Tests for the SessionLog class."""

    def test_session_log_creation(self):
        """Test creating a SessionLog instance."""
        session = SessionLog(
            agent_id="agent_001",
            session_id="session_001",
        )
        assert session.agent_id == "agent_001"
        assert session.session_id == "session_001"
        assert session.status == "active"
        assert len(session.events) == 0

    def test_add_event(self, sample_session_log, sample_events):
        """Test adding events to session."""
        initial_count = len(sample_session_log.events)
        new_event = Event(id="evt_new", type=EventType.INFO, timestamp=datetime.now(), content="New")
        sample_session_log.add_event(new_event)
        assert len(sample_session_log.events) == initial_count + 1

    def test_get_events_by_type(self, sample_session_log):
        """Test filtering events by type."""
        llm_calls = sample_session_log.get_events_by_type(EventType.LLM_CALL)
        assert len(llm_calls) == 1
        assert llm_calls[0].type == EventType.LLM_CALL

    def test_get_events_after(self, sample_session_log):
        """Test getting events after a timestamp."""
        base_time = datetime(2025, 2, 11, 10, 0, 0)
        events = sample_session_log.get_events_after(base_time)
        assert len(events) == 0  # All events are at the same time

    def test_total_tokens(self, sample_session_log):
        """Test total_tokens calculation."""
        assert sample_session_log.total_tokens == 150  # 100 prompt + 50 completion

    def test_llm_call_count(self, sample_session_log):
        """Test LLM call count."""
        assert sample_session_log.llm_call_count == 1

    def test_tool_call_count(self, sample_session_log):
        """Test tool call count."""
        assert sample_session_log.tool_call_count == 1

    def test_error_count(self, sample_session_log):
        """Test error count."""
        assert sample_session_log.error_count == 1

    def test_complete(self, sample_session_log):
        """Test marking session as completed."""
        sample_session_log.complete()
        assert sample_session_log.status == "completed"
        assert sample_session_log.ended_at is not None

    def test_mark_error(self, sample_session_log):
        """Test marking session as error."""
        sample_session_log.mark_error()
        assert sample_session_log.status == "error"
        assert sample_session_log.ended_at is not None


class TestEnums:
    """Tests for enum types."""

    def test_visualization_mode(self):
        """Test VisualizationMode enum."""
        assert VisualizationMode.GRAPHVIZ.value == "graphviz"
        assert VisualizationMode.AGRAPH.value == "agraph"
        assert VisualizationMode.PLOTLY.value == "plotly"

    def test_workspace_view_mode(self):
        """Test WorkspaceViewMode enum."""
        assert WorkspaceViewMode.EXPANDER.value == "expander"
        assert WorkspaceViewMode.CHAT.value == "chat"
        assert WorkspaceViewMode.TABLE.value == "table"
        assert WorkspaceViewMode.MARKDOWN.value == "markdown"
