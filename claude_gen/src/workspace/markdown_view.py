"""Markdown-based workspace view.

This module provides a workspace view rendering events as formatted
markdown for a clean, document-style display.
"""

import streamlit as st
from typing import Optional, Dict, Any

from .base import BaseWorkspaceView
from ..models.session import SessionLog, Event
from ..utils.formatters import format_event_content


class MarkdownView(BaseWorkspaceView):
    """Workspace view rendering events as formatted markdown.

    Provides a clean, readable document-style view of the session
    with proper markdown formatting.
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the markdown view.

        Args:
            config: Optional configuration. Supports:
                - show_timestamps: Show timestamps, default True
                - include_headers: Include document headers, default True
                - show_metadata: Show metadata sections, default True
                - show_session_summary: Show summary at top, default True
        """
        super().__init__(config)
        self._show_timestamps = self.get_config("show_timestamps", True)
        self._include_headers = self.get_config("include_headers", True)
        self._show_metadata = self.get_config("show_metadata", True)
        self._show_session_summary = self.get_config("show_session_summary", True)

    @property
    def name(self) -> str:
        """Return the display name."""
        return "Markdown View"

    @property
    def description(self) -> str:
        """Return the description."""
        return "Clean document-style rendering"

    def render(self, session_log: SessionLog) -> None:
        """Render events as markdown."""
        # Build markdown content
        md_content = self._build_markdown(session_log)

        # Display using st.markdown
        st.markdown(md_content)

    def _build_markdown(self, session_log: SessionLog) -> str:
        """Build the full markdown content.

        Args:
            session_log: The session log to format.

        Returns:
            The complete markdown content.
        """
        lines = []

        # Header
        if self._include_headers:
            lines.append(f"# Session: {session_log.session_id}")
            lines.append("")
            lines.append("**Session Information**")
            lines.append("")
            lines.append(f"- **Agent ID:** {session_log.agent_id}")
            lines.append(f"- **Status:** {session_log.status}")
            lines.append(f"- **Total Events:** {session_log.event_count}")
            lines.append(f"- **Total Tokens:** {session_log.total_tokens}")

            if session_log.duration_seconds:
                lines.append(f"- **Duration:** {session_log.duration_seconds:.2f} seconds")

            lines.append("")
            lines.append("---")
            lines.append("")

        # Summary section
        if self._show_session_summary:
            lines.append("## Summary")
            lines.append("")
            lines.append(f"- **LLM Calls:** {session_log.llm_call_count}")
            lines.append(f"- **Tool Calls:** {session_log.tool_call_count}")
            lines.append(f"- **Errors:** {session_log.error_count}")
            lines.append("")
            lines.append("---")
            lines.append("")

        # Events
        lines.append("## Events")
        lines.append("")

        for i, event in enumerate(session_log.events):
            lines.append(f"### {i + 1}. {self._format_event_title(event)}")

            if self._show_timestamps:
                lines.append(f"*{event.timestamp.strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]}*")
                lines.append("")

            # Event content
            content = format_event_content(event)
            lines.append(content)
            lines.append("")

            # Additional info
            if event.model:
                lines.append(f"**Model:** `{event.model}`")
                lines.append("")

            if event.tool_name:
                lines.append(f"**Tool:** `{event.tool_name}`")
                lines.append("")

            # Tokens
            if event.total_tokens > 0:
                token_parts = []
                if event.prompt_tokens:
                    token_parts.append(f"Prompt: {event.prompt_tokens}")
                if event.completion_tokens:
                    token_parts.append(f"Completion: {event.completion_tokens}")
                if token_parts:
                    lines.append(f"**Tokens:** {' | '.join(token_parts)}")
                    lines.append("")

            # Metadata
            if self._show_metadata and event.metadata:
                lines.append("<details>")
                lines.append("<summary>Metadata</summary>")
                lines.append("")
                lines.append("```json")
                import json
                lines.append(json.dumps(event.metadata, indent=2, default=str))
                lines.append("```")
                lines.append("</details>")
                lines.append("")

            lines.append("---")
            lines.append("")

        return "\n".join(lines)

    def _format_event_title(self, event: Event) -> str:
        """Format event title with appropriate icon.

        Args:
            event: The event to format.

        Returns:
            Formatted event title.
        """
        icons = {
            "agent_start": "🚀 Agent Start",
            "agent_end": "🏁 Agent End",
            "llm_call": "💬 LLM Call",
            "llm_response": "🤖 LLM Response",
            "tool_call": "🔧 Tool Call",
            "tool_result": "📊 Tool Result",
            "error": "❌ Error",
            "info": "ℹ️ Info",
        }

        return icons.get(event.type.value, f"• {event.type.value.title()}")
