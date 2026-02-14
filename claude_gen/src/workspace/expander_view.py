"""Expander-based workspace view.

This module provides a workspace view using Streamlit's expanders
for collapsible panels.
"""

import streamlit as st
from typing import Optional, Dict, Any, List

from .base import BaseWorkspaceView
from ..models.session import SessionLog, Event, EventType
from ..models.common import AgentStatus
from ..utils.color_utils import get_event_color, get_status_color
from ..utils.formatters import format_event_content


class ExpanderView(BaseWorkspaceView):
    """Workspace view using Streamlit expanders for collapsible panels.

    Each event type gets its own expander, allowing users to
    expand/collapse to see details. Events can be grouped by type
    or displayed chronologically.
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the expander view.

        Args:
            config: Optional configuration. Supports:
                - group_by_type: Group events by type, default True
                - show_timestamps: Show timestamps, default True
                - show_session_summary: Show summary at top, default True
        """
        super().__init__(config)
        self._group_by_type = self.get_config("group_by_type", True)
        self._show_timestamps = self.get_config("show_timestamps", True)
        self._show_session_summary = self.get_config("show_session_summary", True)

    @property
    def name(self) -> str:
        """Return the display name."""
        return "Collapsible Panels"

    @property
    def description(self) -> str:
        """Return the description."""
        return "Expandable sections for each event type"

    def render(self, session_log: SessionLog) -> None:
        """Render expanders for each event type."""
        st.subheader(f"Session: {session_log.session_id}")

        # Session summary
        if self._show_session_summary:
            self._render_summary(session_log)

        if not session_log.events:
            st.info("No events in this session")
            return

        if self._group_by_type:
            self._render_grouped(session_log)
        else:
            self._render_chronological(session_log)

    def _render_summary(self, session_log: SessionLog) -> None:
        """Render the session summary."""
        with st.expander("Session Summary", expanded=True):
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total Events", session_log.event_count)
            col2.metric("Total Tokens", session_log.total_tokens)
            col3.metric("LLM Calls", session_log.llm_call_count)
            col4.metric("Status", session_log.status)

            if session_log.duration_seconds:
                st.caption(f"Duration: {session_log.duration_seconds:.2f} seconds")

    def _render_grouped(self, session_log: SessionLog) -> None:
        """Render events grouped by type in separate expanders."""
        event_types: List[tuple[EventType, str, str]] = [
            (EventType.AGENT_START, "🚀 Agent Starts", "info"),
            (EventType.AGENT_END, "🏁 Agent Ends", "info"),
            (EventType.LLM_CALL, "💬 LLM Calls", "chat"),
            (EventType.LLM_RESPONSE, "🤖 LLM Responses", "chat"),
            (EventType.TOOL_CALL, "🔧 Tool Calls", "code"),
            (EventType.TOOL_RESULT, "📊 Tool Results", "code"),
            (EventType.ERROR, "❌ Errors", "error"),
            (EventType.INFO, "ℹ️ Information", "info"),
        ]

        for event_type, title, icon in event_types:
            events = session_log.get_events_by_type(event_type)
            if not events:
                continue

            with st.expander(f"{title} ({len(events)})", expanded=False):
                for i, event in enumerate(events):
                    st.divider()
                    self._render_event(event, i + 1)

    def _render_chronological(self, session_log: SessionLog) -> None:
        """Render events chronologically in expanders."""
        for i, event in enumerate(session_log.events):
            with st.expander(f"{event.type.value.title()} - {i + 1}", expanded=False):
                self._render_event(event, i + 1)

    def _render_event(self, event: Event, index: int) -> None:
        """Render a single event."""
        # Header
        col1, col2 = st.columns([4, 1])

        with col1:
            if self._show_timestamps:
                st.caption(event.timestamp.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3])

            # Color code event header
            color = get_event_color(event.type)
            st.markdown(
                f'<span style="color:{color};font-weight:bold;">{event.type.value.upper()}</span>',
                unsafe_allow_html=True,
            )

        with col2:
            st.markdown(f"#{index}")

        # Render content
        content = format_event_content(event)
        st.markdown(content)

        # Show additional info based on event type
        if event.is_llm_event():
            if event.model:
                st.caption(f"Model: {event.model}")
            if event.prompt_tokens or event.completion_tokens:
                token_info = []
                if event.prompt_tokens:
                    token_info.append(f"Prompt: {event.prompt_tokens}")
                if event.completion_tokens:
                    token_info.append(f"Completion: {event.completion_tokens}")
                st.caption(" | ".join(token_info))

        elif event.is_tool_event():
            if event.tool_name:
                st.caption(f"Tool: {event.tool_name}")

        # Show metadata if present
        if event.metadata:
            with st.expander("Metadata"):
                st.json(event.metadata)
