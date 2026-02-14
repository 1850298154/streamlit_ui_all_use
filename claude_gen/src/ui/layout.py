"""Layout management for the application.

This module provides the main layout structure for the application,
managing the sidebar and main content area.
"""

import streamlit as st
from typing import Optional

from ..models.agent import AgentGraph
from ..models.session import SessionLog
from ..state_manager import StateManager
from ..visualizations import create_visualization
from ..workspace import create_workspace_view, WorkspaceViewMode
from ..models.common import VisualizationMode
from .sidebar import Sidebar


class AppLayout:
    """Main application layout manager.

    Manages the split-panel layout with sidebar for controls
    and main content area for visualization and workspace.
    """

    def __init__(self):
        """Initialize the layout."""
        self.sidebar = Sidebar()

    def render(self, graph: AgentGraph, session_logs: dict[str, SessionLog]) -> None:
        """Render the main application layout.

        Args:
            graph: The agent graph to visualize.
            session_logs: Dictionary mapping agent IDs to session logs.
        """
        # Render sidebar and get user selections
        viz_mode, workspace_views, auto_refresh, poll_interval = self.sidebar.render()

        # Main content area
        st.title("Multi-Agent Visualization")

        # Render agent selection info
        self._render_agent_info(graph)

        # Split main content into two columns
        col_left, col_right = st.columns([1, 2])

        # Left column: Visualization
        with col_left:
            self._render_visualization(graph, viz_mode)

        # Right column: Workspace
        with col_right:
            self._render_workspace(graph, session_logs, workspace_views)

        # Auto-refresh handling
        if auto_refresh:
            self._handle_auto_refresh(poll_interval)

    def _render_agent_info(self, graph: AgentGraph) -> None:
        """Render agent selection information.

        Args:
            graph: The agent graph.
        """
        selected_agent_id = StateManager.get_selected_agent()

        if selected_agent_id:
            agent = graph.get_agent(selected_agent_id)
            if agent:
                st.info(
                    f"**Selected Agent:** {agent.name} ({agent.type.value}) - Status: {agent.status.value}"
                )
        else:
            st.info("Click on an agent in the visualization to view its workspace")

    def _render_visualization(self, graph: AgentGraph, viz_mode: VisualizationMode) -> None:
        """Render the agent visualization.

        Args:
            graph: The agent graph to visualize.
            viz_mode: The visualization mode to use.
        """
        st.subheader("Agent Relationships")

        try:
            viz = create_visualization(viz_mode)
            selected_id = viz.render(graph)

            # Update state if selection changed
            if selected_id and selected_id != StateManager.get_selected_agent():
                StateManager.set_selected_agent(selected_id)

        except Exception as e:
            st.error(f"Error rendering visualization: {e}")
            print(f"Visualization error: {e}")
            import traceback
            print(traceback.format_exc())

    def _render_workspace(
        self, graph: AgentGraph, session_logs: dict[str, SessionLog], workspace_views: list[WorkspaceViewMode]
    ) -> None:
        """Render the workspace for the selected agent.

        Args:
            graph: The agent graph.
            session_logs: Dictionary mapping agent IDs to session logs.
            workspace_views: List of active workspace view modes.
        """
        selected_agent_id = StateManager.get_selected_agent()

        if not selected_agent_id:
            st.info("Select an agent to view its workspace")
            return

        # Get session log for selected agent
        session_log = session_logs.get(selected_agent_id)

        if not session_log:
            st.warning(f"No session data found for agent `{selected_agent_id}`")
            return

        st.subheader(f"Workspace: {session_log.session_id}")

        # Render each selected view
        for i, view_mode in enumerate(workspace_views):
            if i > 0:
                st.divider()

            try:
                view = create_workspace_view(view_mode)
                view.render(session_log)
            except Exception as e:
                st.error(f"Error rendering {view_mode.value} view: {e}")

    def _handle_auto_refresh(self, poll_interval: int) -> None:
        """Handle auto-refresh logic.

        Args:
            poll_interval: Poll interval in seconds.
        """
        import time

        # Check if refresh is needed
        if StateManager.should_refresh():
            StateManager.update_refresh_time()
            st.rerun()
