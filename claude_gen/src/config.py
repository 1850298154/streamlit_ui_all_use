"""Application configuration.

This module contains configuration constants and settings for
the multi-agent visualization application.
"""

from pathlib import Path
from typing import Optional

# Application metadata
APP_NAME = "Multi-Agent Visualization"
APP_VERSION = "0.1.0"
APP_TITLE = f"{APP_NAME} v{APP_VERSION}"

# Directory paths
PROJECT_ROOT = Path(__file__).parent.parent.parent
DATA_DIR = PROJECT_ROOT / "data"
SESSIONS_DIR = DATA_DIR / "sessions"
AGENTS_FILE = DATA_DIR / "agents.json"

# Default values
DEFAULT_POLL_INTERVAL = 1  # seconds (as per user requirement)
DEFAULT_VISUALIZATION_MODE = "agraph"  # Interactive Network
DEFAULT_WORKSPACE_VIEWS = ["expander"]  # Collapsible Panels

# Auto-refresh settings
AUTO_REFRESH_ENABLED = True
MIN_POLL_INTERVAL = 1  # seconds
MAX_POLL_INTERVAL = 10  # seconds

# Visualization settings
VIZ_DEFAULT_HEIGHT = 400  # pixels
VIZ_DEFAULT_DIRECTION = "TB"  # Top to Bottom

# Workspace view settings
MAX_CONTENT_LENGTH = 200  # characters for truncated content
SHOW_SESSION_SUMMARY = True
SHOW_TIMESTAMPS = True

# Color schemes
STATUS_COLOR_SCHEME = "default"  # default, light, dark
EVENT_COLOR_SCHEME = "default"

# Error handling
SHOW_ERROR_DETAILS = True
LOG_ERRORS = True

# Feature flags
ENABLE_DEMO_DATA_GENERATION = True
ENABLE_AUTO_DETECTION = True
ENABLE_CACHING = True

# Helper functions for getting paths
def get_agents_file() -> Path:
    """Get the agents JSON file path.

    Returns:
        Path to the agents.json file.
    """
    return AGENTS_FILE

def get_sessions_dir() -> Path:
    """Get the sessions directory path.

    Returns:
        Path to the sessions directory.
    """
    return SESSIONS_DIR

def get_session_file(agent_id: str) -> Path:
    """Get the session file path for a specific agent.

    Args:
        agent_id: The agent ID.

    Returns:
        Path to the agent's session JSON file.
    """
    return SESSIONS_DIR / f"{agent_id}.json"
