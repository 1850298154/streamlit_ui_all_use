"""Reusable UI components for the application.

This module provides common UI components used throughout
the application.
"""

import streamlit as st
from typing import Optional, Any, List

from ..models.agent import Agent, AgentStatus
from ..models.session import SessionLog
from ..utils.color_utils import get_status_color, get_agent_type_color


class StatusIndicator:
    """Status indicator component for agents."""

    @staticmethod
    def render(status: AgentStatus, label: Optional[str] = None) -> None:
        """Render a status indicator.

        Args:
            status: The agent status.
            label: Optional label to display.
        """
        color = get_status_color(status)

        if label:
            st.markdown(
                f'<span style="background-color:{color};color:white;'
                f'padding:4px 8px;border-radius:4px;font-size:12px;">'
                f'{label}: {status.value}'
                f"</span>",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f'<span style="background-color:{color};color:white;'
                f'padding:4px 8px;border-radius:4px;font-size:12px;">'
                f'{status.value}'
                f"</span>",
                unsafe_allow_html=True,
            )


class MetricsDisplay:
    """Metrics display component for showing key metrics."""

    @staticmethod
    def render(metrics: dict[str, Any], columns: int = 4) -> None:
        """Render metrics in a grid.

        Args:
            metrics: Dictionary of metric labels to values.
            columns: Number of columns for the grid.
        """
        cols = st.columns(columns)
        for i, (label, value) in enumerate(metrics.items()):
            with cols[i % columns]:
                st.metric(label, value)


class AgentCard:
    """Agent card component for displaying agent information."""

    @staticmethod
    def render(agent: Agent) -> None:
        """Render an agent card.

        Args:
            agent: The agent to display.
        """
        status_color = get_status_color(agent.status)
        type_color = get_agent_type_color(agent.type)

        with st.container():
            st.markdown(
                f"""
                <div style="
                    border: 2px solid {type_color};
                    border-radius: 8px;
                    padding: 16px;
                    margin: 8px 0;
                    background-color: #f9f9f9;
                ">
                """
                + f"""
                <h3 style="margin:0 0 8px 0;color:#333;">{agent.name}</h3>
                <div style="display:flex;gap:8px;margin-bottom:8px;">
                    <span style="background-color:{type_color};color:white;padding:2px 8px;
                           border-radius:4px;font-size:12px;">{agent.type.value}</span>
                    <span style="background-color:{status_color};color:white;padding:2px 8px;
                           border-radius:4px;font-size:12px;">{agent.status.value}</span>
                </div>
                <p style="margin:0;color:#666;font-size:14px;">{agent.description}</p>
                <p style="margin:8px 0 0 0;color:#999;font-size:12px;">ID: {agent.id}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )


class SessionInfoCard:
    """Session information card component."""

    @staticmethod
    def render(session: SessionLog) -> None:
        """Render a session info card.

        Args:
            session: The session to display.
        """
        cols = st.columns(3)

        with cols[0]:
            st.metric("Events", session.event_count)

        with cols[1]:
            st.metric("Tokens", session.total_tokens)

        with cols[2]:
            st.metric("Duration", f"{session.duration_seconds:.1f}s" if session.duration_seconds else "N/A")

        st.caption(f"Status: {session.status} | Started: {session.started_at.strftime('%H:%M:%S')}")


class LoadingSpinner:
    """Custom loading spinner component."""

    @staticmethod
    def render(message: str = "Loading...") -> Any:
        """Render a loading spinner.

        Args:
            message: Message to display while loading.

        Returns:
            The spinner context manager.
        """
        return st.spinner(message)


class EmptyState:
    """Empty state component for when no data is available."""

    @staticmethod
    def render(message: str, icon: str = "📭") -> None:
        """Render an empty state.

        Args:
            message: Message to display.
            icon: Icon to display.
        """
        st.markdown(
            f"""
            <div style="text-align:center;padding:40px;color:#999;">
                <div style="font-size:48px;margin-bottom:16px;">{icon}</div>
                <div>{message}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


class ErrorDisplay:
    """Error display component."""

    @staticmethod
    def render(error: Exception, context: str = "") -> None:
        """Render an error message.

        Args:
            error: The exception to display.
            context: Optional context about where the error occurred.
        """
        if context:
            st.error(f"{context}: {error}")
        else:
            st.error(str(error))

        with st.expander("Error Details"):
            import traceback

            st.code(traceback.format_exc(), language="python")


class ProgressBar:
    """Progress bar component."""

    @staticmethod
    def render(progress: float, label: str = "") -> None:
        """Render a progress bar.

        Args:
            progress: Progress value between 0 and 1.
            label: Optional label to display.
        """
        st.progress(progress)
        if label:
            st.caption(label)


class Tabs:
    """Custom tabs component."""

    @staticmethod
    def render(options: List[str], key: str = "tabs") -> str:
        """Render tabs and return the selected option.

        Args:
            options: List of tab labels.
            key: Unique key for the tabs.

        Returns:
            The selected tab label.
        """
        return st.selectbox("", options, key=key, label_visibility="collapsed")
