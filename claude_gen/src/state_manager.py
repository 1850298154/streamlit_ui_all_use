"""Session state management for the Streamlit application.

This module provides a clean interface for managing application state
that persists across Streamlit reruns.
"""

import time
import streamlit as st
from dataclasses import dataclass, field, asdict
from typing import Optional, List, Dict, Any

from .models.common import VisualizationMode, WorkspaceViewMode


@dataclass
class AppState:
    """Application state persisted in Streamlit session state.

    This dataclass contains all state that needs to persist across
    Streamlit reruns, such as selected agent, visualization mode,
    and workspace view preferences.
    """

    # Agent selection
    selected_agent_id: Optional[str] = None

    # Visualization mode (for left sidebar)
    visualization_mode: VisualizationMode = VisualizationMode.AGRAPH

    # Workspace view modes (for right panel - multiple can be selected)
    workspace_view_modes: List[WorkspaceViewMode] = field(default_factory=lambda: [WorkspaceViewMode.EXPANDER])

    # Auto-refresh settings
    auto_refresh: bool = True
    poll_interval: int = 1  # 1 second as per user requirement
    last_refresh_time: float = 0.0

    # Expanded sections state (for remembering which sections are expanded)
    expanded_sections: Dict[str, bool] = field(default_factory=dict)

    # First visit flag (for showing welcome message)
    first_visit: bool = True

    def to_dict(self) -> Dict[str, Any]:
        """Convert state to dictionary (for debugging/logging)."""
        result = asdict(self)
        # Convert enums to their values
        result["visualization_mode"] = self.visualization_mode.value
        result["workspace_view_modes"] = [m.value for m in self.workspace_view_modes]
        return result


class StateManager:
    """Manages Streamlit session state for the application.

    Provides a clean interface for reading/writing application state.
    All state is stored under a single key in st.session_state.
    """

    STATE_KEY = "multi_agent_viz_state"

    @classmethod
    def initialize(cls) -> AppState:
        """Initialize session state if not already set.

        Returns:
            The current AppState instance.
        """
        if cls.STATE_KEY not in st.session_state:
            st.session_state[cls.STATE_KEY] = AppState()
        return cls.get_state()

    @classmethod
    def get_state(cls) -> AppState:
        """Get current application state.

        Returns:
            The current AppState instance.
        """
        return st.session_state[cls.STATE_KEY]

    @classmethod
    def update_state(cls, **kwargs) -> None:
        """Update state with new values.

        Args:
            **kwargs: Key-value pairs of state attributes to update.
                     Only attributes that exist in AppState will be updated.
        """
        state = cls.get_state()
        for key, value in kwargs.items():
            if hasattr(state, key):
                setattr(state, key, value)
        st.session_state[cls.STATE_KEY] = state

    @classmethod
    def reset_state(cls) -> None:
        """Reset the application state to defaults."""
        st.session_state[cls.STATE_KEY] = AppState()

    # Agent selection methods
    @classmethod
    def set_selected_agent(cls, agent_id: Optional[str]) -> None:
        """Set the currently selected agent.

        Args:
            agent_id: The ID of the agent to select, or None to clear selection.
        """
        cls.update_state(selected_agent_id=agent_id)

    @classmethod
    def get_selected_agent(cls) -> Optional[str]:
        """Get the currently selected agent ID.

        Returns:
            The selected agent ID, or None if no agent is selected.
        """
        return cls.get_state().selected_agent_id

    # Visualization mode methods
    @classmethod
    def set_visualization_mode(cls, mode: VisualizationMode) -> None:
        """Set the visualization mode.

        Args:
            mode: The visualization mode to set.
        """
        cls.update_state(visualization_mode=mode)

    @classmethod
    def get_visualization_mode(cls) -> VisualizationMode:
        """Get the current visualization mode.

        Returns:
            The current visualization mode.
        """
        return cls.get_state().visualization_mode

    # Workspace view methods
    @classmethod
    def set_workspace_views(cls, modes: List[WorkspaceViewMode]) -> None:
        """Set the active workspace view modes.

        Args:
            modes: List of workspace view modes to set as active.
        """
        cls.update_state(workspace_view_modes=modes)

    @classmethod
    def get_workspace_views(cls) -> List[WorkspaceViewMode]:
        """Get the active workspace view modes.

        Returns:
            List of active workspace view modes.
        """
        return cls.get_state().workspace_view_modes

    @classmethod
    def toggle_workspace_view(cls, mode: WorkspaceViewMode) -> None:
        """Toggle a workspace view mode on/off.

        Args:
            mode: The workspace view mode to toggle.
        """
        state = cls.get_state()
        if mode in state.workspace_view_modes:
            state.workspace_view_modes.remove(mode)
        else:
            state.workspace_view_modes.append(mode)
        st.session_state[cls.STATE_KEY] = state

    @classmethod
    def has_workspace_view(cls, mode: WorkspaceViewMode) -> bool:
        """Check if a workspace view mode is active.

        Args:
            mode: The workspace view mode to check.

        Returns:
            True if the view mode is active, False otherwise.
        """
        return mode in cls.get_state().workspace_view_modes

    # Auto-refresh methods
    @classmethod
    def set_auto_refresh(cls, enabled: bool) -> None:
        """Set auto-refresh enabled state.

        Args:
            enabled: Whether auto-refresh should be enabled.
        """
        cls.update_state(auto_refresh=enabled)

    @classmethod
    def is_auto_refresh_enabled(cls) -> bool:
        """Check if auto-refresh is enabled.

        Returns:
            True if auto-refresh is enabled, False otherwise.
        """
        return cls.get_state().auto_refresh

    @classmethod
    def set_poll_interval(cls, interval: int) -> None:
        """Set the poll interval in seconds.

        Args:
            interval: Poll interval in seconds.
        """
        cls.update_state(poll_interval=interval)

    @classmethod
    def get_poll_interval(cls) -> int:
        """Get the current poll interval in seconds.

        Returns:
            The poll interval in seconds.
        """
        return cls.get_state().poll_interval

    @classmethod
    def update_refresh_time(cls) -> None:
        """Update the last refresh time to current time."""
        cls.update_state(last_refresh_time=time.time())

    @classmethod
    def get_last_refresh_time(cls) -> float:
        """Get the last refresh time as a timestamp.

        Returns:
            The last refresh time as a Unix timestamp.
        """
        return cls.get_state().last_refresh_time

    @classmethod
    def should_refresh(cls) -> bool:
        """Check if a refresh is needed based on poll interval.

        Returns:
            True if enough time has passed since last refresh, False otherwise.
        """
        if not cls.is_auto_refresh_enabled():
            return False

        interval = cls.get_poll_interval()
        last_refresh = cls.get_last_refresh_time()
        return (time.time() - last_refresh) >= interval

    # First visit methods
    @classmethod
    def is_first_visit(cls) -> bool:
        """Check if this is the first visit.

        Returns:
            True if this is the first visit, False otherwise.
        """
        return cls.get_state().first_visit

    @classmethod
    def mark_visited(cls) -> None:
        """Mark that the user has visited before."""
        cls.update_state(first_visit=False)

    # Expanded sections methods
    @classmethod
    def is_section_expanded(cls, section_id: str) -> bool:
        """Check if a section is expanded.

        Args:
            section_id: The ID of the section to check.

        Returns:
            True if the section is expanded, False otherwise.
        """
        return cls.get_state().expanded_sections.get(section_id, False)

    @classmethod
    def toggle_section(cls, section_id: str) -> None:
        """Toggle a section's expanded state.

        Args:
            section_id: The ID of the section to toggle.
        """
        state = cls.get_state()
        state.expanded_sections[section_id] = not state.expanded_sections.get(section_id, False)
        st.session_state[cls.STATE_KEY] = state

    @classmethod
    def set_section_expanded(cls, section_id: str, expanded: bool) -> None:
        """Set a section's expanded state.

        Args:
            section_id: The ID of the section.
            expanded: Whether the section should be expanded.
        """
        state = cls.get_state()
        state.expanded_sections[section_id] = expanded
        st.session_state[cls.STATE_KEY] = state
