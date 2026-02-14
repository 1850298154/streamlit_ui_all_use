"""Integration and combination tests."""

import json
import tempfile
from pathlib import Path
from typing import List

import pytest

from src.models.agent import Agent, AgentGraph, AgentStatus, AgentType
from src.models.session import Event, EventType, SessionLog
from src.models.common import VisualizationMode, WorkspaceViewMode
from src.visualizations import create_visualization
from src.workspace import create_workspace_view
from src.state_manager import StateManager
from src.data import save_agent_graph, save_session_log
from datetime import datetime


class TestAgentSelectionFlow:
    """Tests for agent selection flow."""

    def test_visualization_selects_agent(self, sample_agent_graph):
        """Test that visualizations can select agents."""
        viz = create_visualization(VisualizationMode.GRAPHVIZ)
        viz.set_selected_agent("agent_test_001")

        selected = viz.get_selected_agent()
        assert selected == "agent_test_001"

    def test_agraph_visualization_preserves_selection(self, sample_agent_graph):
        """Test that AGraph visualization preserves selection across renders."""
        viz = create_visualization(VisualizationMode.AGRAPH)
        viz.set_selected_agent("agent_test_001")

        # Simulate re-rendering (new instance)
        viz2 = create_visualization(VisualizationMode.AGRAPH)
        # State would be managed by StateManager in real app
        assert viz2.get_selected_agent() is None  # Different instance


class TestVisualizationModeSwitching:
    """Tests for switching between visualization modes."""

    def test_switch_from_graphviz_to_agraph(self, sample_agent_graph):
        """Test switching from Graphviz to AGraph mode."""
        viz1 = create_visualization(VisualizationMode.GRAPHVIZ)
        viz1.set_selected_agent("agent_test_001")

        # Switch mode
        viz2 = create_visualization(VisualizationMode.AGRAPH)
        viz2.set_selected_agent("agent_test_001")

        assert viz1.name == "Graphviz"
        assert viz2.name == "Interactive Network"
        assert viz1.supports_click is False
        assert viz2.supports_click is True

    def test_all_visualization_modes_available(self):
        """Test that all visualization modes are available."""
        modes = [VisualizationMode.GRAPHVIZ, VisualizationMode.AGRAPH, VisualizationMode.PLOTLY]

        for mode in modes:
            viz = create_visualization(mode)
            assert viz is not None
            assert viz.name != ""


class TestWorkspaceViewCombination:
    """Tests for combining multiple workspace views."""

    def test_single_workspace_view(self, sample_session_log):
        """Test rendering with a single workspace view."""
        view1 = create_workspace_view(WorkspaceViewMode.EXPANDER)
        assert view1.name == "Collapsible Panels"

    def test_multiple_workspace_views_different_modes(self, sample_session_log):
        """Test creating multiple workspace views with different modes."""
        modes = [
            WorkspaceViewMode.EXPANDER,
            WorkspaceViewMode.CHAT,
            WorkspaceViewMode.TABLE,
            WorkspaceViewMode.MARKDOWN,
        ]

        views = [create_workspace_view(mode) for mode in modes]

        assert len(views) == 4
        assert all(v is not None for v in views)

        # Each view should have a different name
        names = [v.name for v in views]
        assert len(names) == len(set(names))

    def test_combination_of_all_views(self, sample_session_log):
        """Test combining all available workspace views."""
        views = [
            create_workspace_view(WorkspaceViewMode.EXPANDER),
            create_workspace_view(WorkspaceViewMode.CHAT),
            create_workspace_view(WorkspaceViewMode.TABLE),
            create_workspace_view(WorkspaceViewMode.MARKDOWN),
        ]

        # Each view should be able to handle the same session
        for view in views:
            # Just ensure they can be created without errors
            assert view is not None

    def test_view_combination_with_config(self, sample_session_log):
        """Test creating multiple views with different configurations."""
        view1 = create_workspace_view(WorkspaceViewMode.EXPANDER, {"group_by_type": True})
        view2 = create_workspace_view(WorkspaceViewMode.CHAT, {"show_metadata": False})
        view3 = create_workspace_view(WorkspaceViewMode.TABLE, {"show_all_columns": True})

        assert view1.get_config("group_by_type") is True
        assert view2.get_config("show_metadata") is False
        assert view3.get_config("show_all_columns") is True


class TestStateManagerIntegration:
    """Tests for state manager integration."""

    def test_state_manager_persists_agent_selection(self):
        """Test that StateManager persists agent selection."""
        # This would work in a real Streamlit session
        # For testing, we just verify the API works
        StateManager.initialize()
        StateManager.set_selected_agent("test_agent")
        assert StateManager.get_selected_agent() == "test_agent"

    def test_state_manager_workspace_views(self):
        """Test StateManager workspace view management."""
        StateManager.initialize()

        # Initial state already contains EXPANDER, so toggling it will remove it
        StateManager.toggle_workspace_view(WorkspaceViewMode.EXPANDER)
        StateManager.toggle_workspace_view(WorkspaceViewMode.CHAT)

        views = StateManager.get_workspace_views()
        assert len(views) == 1
        assert WorkspaceViewMode.EXPANDER not in views
        assert WorkspaceViewMode.CHAT in views

        # Add back EXPANDER
        StateManager.toggle_workspace_view(WorkspaceViewMode.EXPANDER)
        views = StateManager.get_workspace_views()
        assert len(views) == 2
        assert WorkspaceViewMode.EXPANDER in views
        assert WorkspaceViewMode.CHAT in views

        # Remove one view
        StateManager.toggle_workspace_view(WorkspaceViewMode.CHAT)
        views = StateManager.get_workspace_views()
        assert len(views) == 1
        assert WorkspaceViewMode.CHAT not in views


class TestFullDataFlow:
    """Tests for the complete data flow."""

    def test_save_and_load_agent_graph(self, temp_directory):
        """Test saving and loading agent graph."""
        # Create sample graph
        graph = AgentGraph()
        agent1 = Agent(
            id="agent_001",
            name="Agent 1",
            type=AgentType.WORKER,
            status=AgentStatus.RUNNING,
        )
        agent2 = Agent(
            id="agent_002",
            name="Agent 2",
            type=AgentType.WORKER,
            status=AgentStatus.IDLE,
        )
        graph.add_agent(agent1)
        graph.add_agent(agent2)

        # Save
        agents_file = temp_directory / "agents.json"
        save_agent_graph(graph, agents_file)

        # Load
        from src.data.loader import load_agent_graph

        loaded_graph = load_agent_graph(agents_file)
        assert loaded_graph.agent_count == 2
        assert "agent_001" in loaded_graph.agents
        assert "agent_002" in loaded_graph.agents

    def test_save_and_load_session_log(self, temp_directory):
        """Test saving and loading session log."""
        # Create sample session
        session = SessionLog(
            agent_id="agent_001",
            session_id="session_001",
            events=[
                Event(
                    id="evt_001",
                    type=EventType.INFO,
                    timestamp=datetime.now(),
                    content="Test event",
                )
            ],
        )

        # Save
        session_file = temp_directory / "session.json"
        save_session_log(session, session_file)

        # Load
        from src.data.loader import load_session_log

        loaded_session = load_session_log(session_file)
        assert loaded_session.agent_id == "agent_001"
        assert loaded_session.session_id == "session_001"
        assert len(loaded_session.events) == 1


class TestVisualizationAndViewIntegration:
    """Tests for integration between visualizations and workspace views."""

    def test_graphviz_with_all_workspace_views(self, sample_agent_graph, sample_session_log):
        """Test Graphviz visualization with all workspace views."""
        viz = create_visualization(VisualizationMode.GRAPHVIZ)

        views = [
            create_workspace_view(WorkspaceViewMode.EXPANDER),
            create_workspace_view(WorkspaceViewMode.CHAT),
            create_workspace_view(WorkspaceViewMode.TABLE),
            create_workspace_view(WorkspaceViewMode.MARKDOWN),
        ]

        assert viz is not None
        assert len(views) == 4

    def test_agraph_with_all_workspace_views(self, sample_agent_graph, sample_session_log):
        """Test AGraph visualization with all workspace views."""
        viz = create_visualization(VisualizationMode.AGRAPH)

        views = [
            create_workspace_view(WorkspaceViewMode.EXPANDER),
            create_workspace_view(WorkspaceViewMode.CHAT),
            create_workspace_view(WorkspaceViewMode.TABLE),
            create_workspace_view(WorkspaceViewMode.MARKDOWN),
        ]

        assert viz is not None
        assert len(views) == 4

    def test_plotly_with_all_workspace_views(self, sample_agent_graph, sample_session_log):
        """Test Plotly visualization with all workspace views."""
        viz = create_visualization(VisualizationMode.PLOTLY)

        views = [
            create_workspace_view(WorkspaceViewMode.EXPANDER),
            create_workspace_view(WorkspaceViewMode.CHAT),
            create_workspace_view(WorkspaceViewMode.TABLE),
            create_workspace_view(WorkspaceViewMode.MARKDOWN),
        ]

        assert viz is not None
        assert len(views) == 4


class TestViewCombinationScenarios:
    """Tests for specific view combination scenarios."""

    def test_expanders_only(self):
        """Test using only Expander view."""
        view = create_workspace_view(WorkspaceViewMode.EXPANDER)
        assert view.name == "Collapsible Panels"

    def test_chat_only(self):
        """Test using only Chat view."""
        view = create_workspace_view(WorkspaceViewMode.CHAT)
        assert view.name == "Chat Flow"

    def test_table_only(self):
        """Test using only Table view."""
        view = create_workspace_view(WorkspaceViewMode.TABLE)
        assert view.name == "Table View"

    def test_markdown_only(self):
        """Test using only Markdown view."""
        view = create_workspace_view(WorkspaceViewMode.MARKDOWN)
        assert view.name == "Markdown View"

    def test_expander_and_table(self):
        """Test combining Expander and Table views."""
        views = [
            create_workspace_view(WorkspaceViewMode.EXPANDER),
            create_workspace_view(WorkspaceViewMode.TABLE),
        ]
        assert len(views) == 2
        assert views[0].name != views[1].name

    def test_chat_and_markdown(self):
        """Test combining Chat and Markdown views."""
        views = [
            create_workspace_view(WorkspaceViewMode.CHAT),
            create_workspace_view(WorkspaceViewMode.MARKDOWN),
        ]
        assert len(views) == 2
        assert views[0].name != views[1].name

    def test_all_four_views(self):
        """Test combining all four views."""
        views = [
            create_workspace_view(WorkspaceViewMode.EXPANDER),
            create_workspace_view(WorkspaceViewMode.CHAT),
            create_workspace_view(WorkspaceViewMode.TABLE),
            create_workspace_view(WorkspaceViewMode.MARKDOWN),
        ]
        assert len(views) == 4

        # Verify all names are unique
        names = [v.name for v in views]
        assert len(names) == len(set(names))


class TestAgentGraphTraversal:
    """Tests for agent graph traversal in integration context."""

    def test_get_all_agents_from_root(self, sample_agent_graph):
        """Test getting all agents from root."""
        roots = sample_agent_graph.root_ids
        assert len(roots) == 1

        # Get all descendants
        root_id = roots[0]
        descendants = sample_agent_graph.get_all_descendants(root_id)
        descendant_ids = [a.id for a in descendants]
        assert "agent_test_002" in descendant_ids

    def test_graph_navigates_correctly(self, sample_agent, sample_child_agent):
        """Test that graph navigates correctly between agents."""
        graph = AgentGraph()
        graph.add_agent(sample_agent)
        graph.add_agent(sample_child_agent)

        # Parent to children
        children = graph.get_children(sample_agent.id)
        assert len(children) == 1
        assert children[0].id == sample_child_agent.id

        # Child to parent
        parents = graph.get_parents(sample_child_agent.id)
        assert len(parents) == 1
        assert parents[0].id == sample_agent.id
