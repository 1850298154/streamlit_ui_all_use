"""Data loading utilities for JSON/YAML files.

This module provides functions for loading agent graphs and session logs
from JSON and YAML files.
"""

import json
import warnings
from pathlib import Path
from typing import Optional, Union

from ..models.agent import AgentGraph
from ..models.session import SessionLog


# Suppress PyYAML deprecation warning for yaml.load()
warnings.filterwarnings("ignore", ".*YAMLLoadWarning.*")


def load_agent_graph(
    file_path: Union[str, Path],
) -> AgentGraph:
    """Load an agent graph from a JSON file.

    Args:
        file_path: Path to the agents.json file.

    Returns:
        AgentGraph instance populated with data from the file.

    Raises:
        FileNotFoundError: If the file doesn't exist.
        json.JSONDecodeError: If the file contains invalid JSON.
        ValueError: If the file structure is invalid.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Agent graph file not found: {file_path}")

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise json.JSONDecodeError(f"Invalid JSON in file {file_path}: {e}", e.doc, e.pos)

    # Validate basic structure
    if not isinstance(data, dict):
        raise ValueError(f"Agent graph file must be a dictionary, got {type(data).__name__}")

    if "agents" not in data:
        raise ValueError("Agent graph file must contain 'agents' key")

    if not isinstance(data["agents"], dict):
        raise ValueError("'agents' must be a dictionary")

    return AgentGraph.from_dict(data)


def load_session_log(
    file_path: Union[str, Path],
) -> SessionLog:
    """Load a session log from a JSON file.

    Args:
        file_path: Path to the session JSON file.

    Returns:
        SessionLog instance populated with data from the file.

    Raises:
        FileNotFoundError: If the file doesn't exist.
        json.JSONDecodeError: If the file contains invalid JSON.
        ValueError: If the file structure is invalid.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Session log file not found: {file_path}")

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise json.JSONDecodeError(f"Invalid JSON in file {file_path}: {e}", e.doc, e.pos)

    # Validate basic structure
    if not isinstance(data, dict):
        raise ValueError(f"Session log file must be a dictionary, got {type(data).__name__}")

    required_keys = ["agent_id", "session_id"]
    for key in required_keys:
        if key not in data:
            raise ValueError(f"Session log file must contain '{key}' key")

    if "events" in data and not isinstance(data["events"], list):
        raise ValueError("'events' must be a list")

    return SessionLog.from_dict(data)


def save_agent_graph(
    graph: AgentGraph,
    file_path: Union[str, Path],
) -> None:
    """Save an agent graph to a JSON file.

    Args:
        graph: AgentGraph instance to save.
        file_path: Path to save the file to.
    """
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(graph.to_dict(), f, indent=2, ensure_ascii=False)


def save_session_log(
    session_log: SessionLog,
    file_path: Union[str, Path],
) -> None:
    """Save a session log to a JSON file.

    Args:
        session_log: SessionLog instance to save.
        file_path: Path to save the file to.
    """
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(session_log.to_dict(), f, indent=2, ensure_ascii=False, default=str)
