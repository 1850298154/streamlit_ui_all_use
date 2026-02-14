"""Sidebar UI for the application.

This module provides the left sidebar with visualization mode buttons
and workspace view checkboxes.
"""

import streamlit as st
from typing import List

from ..state_manager import StateManager
from ..models.common import VisualizationMode, WorkspaceViewMode
from ..utils.color_utils import get_status_color


class Sidebar:
    """Left sidebar with visualization and workspace view controls.

    The sidebar provides:
    - Visualization mode buttons (Graphviz, AGraph, Plotly)
    - Workspace view checkboxes (Expander, Chat, Table, Markdown)
    - Auto-refresh toggle
    - Poll interval slider
    """

    def __init__(self):
        """Initialize the sidebar."""
        self.state = StateManager.get_state()

    def render(self) -> tuple[VisualizationMode, List[WorkspaceViewMode], bool, int]:
        """Render the sidebar.

        Returns:
            Tuple of:
            - Selected visualization mode
            - Active workspace view modes
            - Auto-refresh enabled
            - Poll interval in seconds
        """
        st.sidebar.header("Controls")

        # Visualization mode section
        viz_mode = self._render_visualization_controls()

        st.sidebar.divider()

        # Workspace view section
        workspace_views = self._render_workspace_view_controls()

        st.sidebar.divider()

        # Auto-refresh section
        auto_refresh, poll_interval = self._render_refresh_controls()

        st.sidebar.divider()

        # Info section
        self._render_info()

        return viz_mode, workspace_views, auto_refresh, poll_interval

    def _render_visualization_controls(self) -> VisualizationMode:
        """Render visualization mode controls.

        Returns:
            Selected visualization mode.
        """
        st.sidebar.subheader("Visualization Mode")

        # Get current mode
        current_mode = StateManager.get_visualization_mode()

        # Render buttons for each mode
        modes = [
            (VisualizationMode.GRAPHVIZ, "📊 Graphviz", "Clean static rendering"),
            (VisualizationMode.AGRAPH, "🔗 Interactive", "Pan, zoom, click"),
            (VisualizationMode.PLOTLY, "📈 Plotly", "Rich features"),
        ]

        # Use button group style
        selected_idx = {
            VisualizationMode.GRAPHVIZ: 0,
            VisualizationMode.AGRAPH: 1,
            VisualizationMode.PLOTLY: 2,
        }.get(current_mode, 1)

        # Create custom button selection
        cols = st.sidebar.columns(3)
        for i, (mode, icon, label) in enumerate(modes):
            with cols[i]:
                is_selected = current_mode == mode
                button_type = "primary" if is_selected else "secondary"

                if st.button(
                    f"{icon}",
                    key=f"viz_btn_{mode.value}",
                    help=label,
                    use_container_width=True,
                    disabled=is_selected,
                ):
                    StateManager.set_visualization_mode(mode)
                    st.rerun()

        # Show current mode text
        st.sidebar.caption(f"Current: **{current_mode.value.title()}**")

        return current_mode

    def _render_workspace_view_controls(self) -> List[WorkspaceViewMode]:
        """Render workspace view checkbox controls.

        Returns:
            List of active workspace view modes.
        """
        st.sidebar.subheader("Workspace Views")

        # Define available views
        view_options = [
            (WorkspaceViewMode.EXPANDER, "Collapsible Panels", "📁"),
            (WorkspaceViewMode.CHAT, "Chat Flow", "💬"),
            (WorkspaceViewMode.TABLE, "Table", "📋"),
            (WorkspaceViewMode.MARKDOWN, "Markdown", "📄"),
        ]

        # Render checkboxes
        active_views = []
        for mode, label, icon in view_options:
            is_checked = StateManager.has_workspace_view(mode)
            if st.checkbox(
                f"{icon} {label}",
                value=is_checked,
                key=f"view_chk_{mode.value}",
            ):
                active_views.append(mode)
                StateManager.set_workspace_views(active_views)
            else:
                if mode in active_views:
                    active_views.remove(mode)
                    StateManager.set_workspace_views(active_views)

        # Ensure at least one view is always selected
        if not active_views:
            StateManager.set_workspace_views([WorkspaceViewMode.EXPANDER])
            active_views = [WorkspaceViewMode.EXPANDER]

        return active_views

    def _render_refresh_controls(self) -> tuple[bool, int]:
        """Render auto-refresh controls.

        Returns:
            Tuple of (auto_refresh_enabled, poll_interval).
        """
        st.sidebar.subheader("Auto-Refresh")

        # Auto-refresh toggle
        auto_refresh = st.sidebar.toggle(
            "Enable Auto-Refresh",
            value=StateManager.is_auto_refresh_enabled(),
            key="auto_refresh_toggle",
        )
        StateManager.set_auto_refresh(auto_refresh)

        # Poll interval slider
        if auto_refresh:
            poll_interval = st.sidebar.slider(
                "Refresh Interval",
                min_value=1,
                max_value=10,
                value=StateManager.get_poll_interval(),
                step=1,
                key="poll_interval_slider",
                help="How often to check for file changes (seconds)",
            )
            StateManager.set_poll_interval(poll_interval)

            st.sidebar.caption(f"Checking every **{poll_interval}s**")
        else:
            poll_interval = StateManager.get_poll_interval()
            st.sidebar.caption("Manual refresh only")

        return auto_refresh, poll_interval

    def _render_info(self) -> None:
        """Render info section."""
        st.sidebar.subheader("Info")

        st.sidebar.caption("Multi-Agent Visualization")
        st.sidebar.caption("v0.1.0")

        st.sidebar.divider()

        # Show selected agent info
        selected_agent = StateManager.get_selected_agent()
        if selected_agent:
            st.sidebar.caption(f"**Selected:** `{selected_agent}`")
        else:
            st.sidebar.caption("No agent selected")

        st.sidebar.caption(f"**Last refresh:** {StateManager.get_last_refresh_time():.0f}")
