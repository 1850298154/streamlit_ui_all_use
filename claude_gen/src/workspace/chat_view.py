"""Chat-based workspace view.

This module provides a workspace view using Streamlit's chat message
components for a conversation-style display.
"""

import streamlit as st
from typing import Optional, Dict, Any

from .base import BaseWorkspaceView
from ..models.session import SessionLog, Event, EventType
from ..utils.formatters import format_event_content


class ChatView(BaseWorkspaceView):
    """Workspace view using Streamlit chat message components.

    Events are displayed as chat messages, similar to a conversation.
    LLM calls/responses are paired, and other events are shown as
    system messages.
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the chat view.

        Args:
            config: Optional configuration. Supports:
                - group_llm_calls: Group LLM call/response pairs, default True
                - show_timestamps: Show timestamps, default True
                - show_metadata: Show metadata in expander, default True
        """
        super().__init__(config)
        self._group_llm_calls = self.get_config("group_llm_calls", True)
        self._show_timestamps = self.get_config("show_timestamps", True)
        self._show_metadata = self.get_config("show_metadata", True)

    @property
    def name(self) -> str:
        """Return the display name."""
        return "Chat Flow"

    @property
    def description(self) -> str:
        """Return the description."""
        return "Conversation-style message display"

    def render(self, session_log: SessionLog) -> None:
        """Render events as chat messages."""
        st.subheader(f"Chat: {session_log.session_id}")

        if not session_log.events:
            st.info("No events in this session")
            return

        # Session info
        st.caption(
            f"Agent: {session_log.agent_id} | "
            f"Events: {session_log.event_count} | "
            f"Tokens: {session_log.total_tokens}"
        )
        st.divider()

        if self._group_llm_calls:
            self._render_grouped_chat(session_log)
        else:
            self._render_linear_chat(session_log)

    def _render_grouped_chat(self, session_log: SessionLog) -> None:
        """Render chat with LLM pairs grouped together."""
        pending_llm_call: Optional[Event] = None

        for event in session_log.events:
            if event.type == EventType.LLM_CALL:
                pending_llm_call = event
            elif event.type == EventType.LLM_RESPONSE and pending_llm_call:
                # Display as a paired conversation
                self._render_llm_pair(pending_llm_call, event)
                pending_llm_call = None
            else:
                # Display other events as info messages
                self._render_system_event(event)

        # Handle unpaired LLM call
        if pending_llm_call:
            self._render_llm_call_only(pending_llm_call)

    def _render_linear_chat(self, session_log: SessionLog) -> None:
        """Render all events linearly as chat messages."""
        for event in session_log.events:
            role = self._get_event_role(event)
            self._render_chat_message(event, role)

    def _render_llm_pair(self, llm_call: Event, llm_response: Event) -> None:
        """Render a paired LLM call and response."""
        # User message (LLM call)
        with st.chat_message("user", avatar="👤"):
            if self._show_timestamps:
                st.caption(f"{llm_call.timestamp.strftime('%H:%M:%S')} | Model: {llm_call.model or 'N/A'}")
            st.markdown(format_event_content(llm_call))

            if llm_call.prompt_tokens:
                st.caption(f"Tokens: {llm_call.prompt_tokens}")

        # Assistant message (LLM response)
        with st.chat_message("assistant", avatar="🤖"):
            if self._show_timestamps:
                st.caption(f"{llm_response.timestamp.strftime('%H:%M:%S')}")
            st.markdown(format_event_content(llm_response))

            if llm_response.completion_tokens:
                st.caption(f"Tokens: {llm_response.completion_tokens}")

    def _render_llm_call_only(self, llm_call: Event) -> None:
        """Render an unpaired LLM call."""
        with st.chat_message("user", avatar="👤"):
            if self._show_timestamps:
                st.caption(f"{llm_call.timestamp.strftime('%H:%M:%S')} | Model: {llm_call.model or 'N/A'}")
            st.markdown(format_event_content(llm_call))

    def _render_system_event(self, event: Event) -> None:
        """Render a system event (non-LLM)."""
        with st.chat_message("system", avatar="ℹ️"):
            if self._show_timestamps:
                st.caption(f"{event.timestamp.strftime('%H:%M:%S')}")

            # Event type badge
            type_colors = {
                EventType.TOOL_CALL: "🔧",
                EventType.TOOL_RESULT: "📊",
                EventType.ERROR: "❌",
                EventType.INFO: "ℹ️",
                EventType.AGENT_START: "🚀",
                EventType.AGENT_END: "🏁",
            }

            icon = type_colors.get(event.type, "•")
            st.markdown(f"**{icon} {event.type.value.title()}**")

            st.markdown(format_event_content(event))

            if event.tool_name:
                st.caption(f"Tool: {event.tool_name}")

            if self._show_metadata and event.metadata:
                with st.expander("Details"):
                    st.json(event.metadata)

    def _render_chat_message(self, event: Event, role: str) -> None:
        """Render a single event as a chat message."""
        avatars = {"user": "👤", "assistant": "🤖", "system": "ℹ️"}

        with st.chat_message(role, avatar=avatars.get(role, "•")):
            if self._show_timestamps:
                st.caption(event.timestamp.strftime("%H:%M:%S"))

            st.markdown(f"**{event.type.value.title()}**")
            st.markdown(format_event_content(event))

            if event.model:
                st.caption(f"Model: {event.model}")
            if event.tool_name:
                st.caption(f"Tool: {event.tool_name}")

            if self._show_metadata and event.metadata:
                with st.expander("Details"):
                    st.json(event.metadata)

    def _get_event_role(self, event: Event) -> str:
        """Determine chat role for an event."""
        role_map = {
            EventType.LLM_CALL: "user",
            EventType.LLM_RESPONSE: "assistant",
            EventType.TOOL_CALL: "user",
            EventType.TOOL_RESULT: "assistant",
            EventType.ERROR: "system",
            EventType.INFO: "system",
            EventType.AGENT_START: "system",
            EventType.AGENT_END: "system",
        }
        return role_map.get(event.type, "system")
