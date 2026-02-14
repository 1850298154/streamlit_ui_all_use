"""Main Streamlit application entry point.

This module contains the main application logic for the
multi-agent visualization application.
"""

import time
from pathlib import Path
from typing import Dict

import streamlit as st

# Absolute imports to avoid circular import issues
from src.state_manager import StateManager
from src.config import (
    APP_TITLE,
    DEFAULT_POLL_INTERVAL,
    AGENTS_FILE,
    SESSIONS_DIR,
)
from src.data import load_agent_graph, load_session_log
from src.data.poller import StreamlitPoller
from src.models.agent import AgentGraph
from src.models.session import SessionLog
from src.ui.layout import AppLayout


def initialize_session_state() -> None:
    """Initialize Streamlit session state."""
    StateManager.initialize()


def load_data() -> tuple[AgentGraph, Dict[str, SessionLog]]:
    """Load agent graph and session logs from files.

    Returns:
        Tuple of (agent_graph, session_logs dict).
    """
    try:
        # Load agent graph
        graph = load_agent_graph(AGENTS_FILE)

        # Load session logs
        session_logs: Dict[str, SessionLog] = {}

        if SESSIONS_DIR.exists():
            for session_file in SESSIONS_DIR.glob("*.json"):
                if session_file.is_file():
                    try:
                        session = load_session_log(session_file)
                        session_logs[session.agent_id] = session
                    except Exception as e:
                        st.warning(f"Could not load session file {session_file}: {e}")

        return graph, session_logs

    except FileNotFoundError as e:
        st.error(f"Data file not found: {e}")
        st.info("Run demo data generator to create sample data:")
        st.code("python -m src.data.demo_generator", language="bash")
        # Return empty data
        return AgentGraph(), {}
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return AgentGraph(), {}


def render_app() -> None:
    """Render the main application."""
    # Page configuration
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Initialize session state
    initialize_session_state()

    # Load data
    graph, session_logs = load_data()

    if not graph.agents:
        st.warning("No agent data found. Please generate demo data first.")
        return

    # Create layout manager
    layout = AppLayout()

    # Render application layout
    layout.render(graph, session_logs)

    # Handle auto-refresh
    handle_auto_refresh()


def handle_auto_refresh() -> None:
    """Handle auto-refresh logic."""
    if not StateManager.is_auto_refresh_enabled():
        return

    poll_interval = StateManager.get_poll_interval()

    # Check if refresh is needed
    if StateManager.should_refresh():
        StateManager.update_refresh_time()
        st.rerun()

    # Schedule next refresh
    time.sleep(0.1)


def main() -> None:
    """Main entry point for the application."""
    render_app()


if __name__ == "__main__":
    main()
