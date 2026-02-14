"""Table-based workspace view.

This module provides a workspace view using Streamlit's dataframe
for tabular display of events.
"""

import streamlit as st
import pandas as pd
from typing import Optional, Dict, Any, List

from .base import BaseWorkspaceView
from ..models.session import SessionLog, Event


class TableView(BaseWorkspaceView):
    """Workspace view using Streamlit dataframe.

    All events are displayed in a tabular format with columns.
    Supports both full column view and simplified view.
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the table view.

        Args:
            config: Optional configuration. Supports:
                - show_all_columns: Show all columns, default False
                - show_statistics: Show statistics section, default True
                - max_content_length: Max content length, default 200
        """
        super().__init__(config)
        self._show_all_columns = self.get_config("show_all_columns", False)
        self._show_statistics = self.get_config("show_statistics", True)
        self._max_content_length = self.get_config("max_content_length", 200)

    @property
    def name(self) -> str:
        """Return the display name."""
        return "Table View"

    @property
    def description(self) -> str:
        """Return the description."""
        return "Tabular display of all events"

    def render(self, session_log: SessionLog) -> None:
        """Render events as a dataframe."""
        st.subheader(f"Events Table: {session_log.session_id}")

        if not session_log.events:
            st.info("No events to display")
            return

        # Convert events to dataframe
        df = self._events_to_dataframe(session_log.events)

        if not df.empty:
            # Column configuration
            column_config = {
                "timestamp": st.column_config.DatetimeColumn("Time", format="YYYY-MM-DD HH:mm:ss"),
                "type": st.column_config.TextColumn("Type"),
                "content": st.column_config.TextColumn("Content", width="large"),
                "model": st.column_config.TextColumn("Model"),
                "tool_name": st.column_config.TextColumn("Tool"),
                "tokens": st.column_config.NumberColumn("Tokens"),
            }

            # Show the dataframe
            if self._show_all_columns:
                st.dataframe(
                    df,
                    column_config=column_config,
                    use_container_width=True,
                    height=400,
                )
            else:
                st.dataframe(
                    df[["timestamp", "type", "content", "model", "tool_name", "tokens"]],
                    column_config=column_config,
                    use_container_width=True,
                    height=400,
                )

            # Statistics
            if self._show_statistics:
                with st.expander("Statistics"):
                    self._render_statistics(session_log)

        else:
            st.info("No events to display")

    def _render_statistics(self, session_log: SessionLog) -> None:
        """Render session statistics."""
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Events", session_log.event_count)
        col2.metric("Unique Types", df["type"].nunique() if not df.empty else 0)
        col3.metric("Total Tokens", session_log.total_tokens)
        col4.metric("Status", session_log.status)

        # Event type breakdown
        st.subheader("Event Type Breakdown")
        event_type_counts = df["type"].value_counts() if not df.empty else pd.Series()
        st.bar_chart(event_type_counts)

        # Token breakdown
        if session_log.llm_call_count > 0:
            st.subheader("Token Breakdown")
            col1, col2 = st.columns(2)
            col1.metric("Prompt Tokens", session_log.prompt_tokens)
            col2.metric("Completion Tokens", session_log.completion_tokens)

    def _events_to_dataframe(self, events: List[Event]) -> pd.DataFrame:
        """Convert events list to pandas DataFrame.

        Args:
            events: List of events to convert.

        Returns:
            DataFrame with event data.
        """
        data = []
        for event in events:
            # Truncate content if too long
            content = event.content
            if len(content) > self._max_content_length:
                content = content[: self._max_content_length] + "..."

            row = {
                "id": event.id,
                "timestamp": event.timestamp,
                "type": event.type.value,
                "content": content,
                "model": event.model or "",
                "prompt_tokens": event.prompt_tokens or 0,
                "completion_tokens": event.completion_tokens or 0,
                "tool_name": event.tool_name or "",
                "error_type": event.error_type or "",
                "tokens": event.total_tokens,
            }
            data.append(row)

        return pd.DataFrame(data)
