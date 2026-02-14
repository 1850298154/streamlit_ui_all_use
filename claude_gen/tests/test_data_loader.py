"""Tests for data loading functionality."""

import json
from pathlib import Path

import pytest

from src.data.loader import load_agent_graph, load_session_log, save_agent_graph, save_session_log
from src.models.agent import Agent, AgentStatus, AgentType
from src.models.session import SessionLog, Event, EventType
from datetime import datetime


class TestLoadAgentGraph:
    """Tests for loading agent graphs."""

    def test_load_agent_graph_success(self, temp_directory, sample_agents_json):
        """Test successfully loading an agent graph from JSON."""
        agents_file = temp_directory / "agents.json"
        with open(agents_file, "w") as f:
            json.dump(sample_agents_json, f)

        graph = load_agent_graph(agents_file)
        assert graph.agent_count == 2
        assert "agent_001" in graph.agents
        assert "agent_002" in graph.agents

    def test_load_agent_graph_file_not_found(self, temp_directory):
        """Test loading from non-existent file raises FileNotFoundError."""
        agents_file = temp_directory / "nonexistent.json"
        with pytest.raises(FileNotFoundError):
            load_agent_graph(agents_file)

    def test_load_agent_graph_invalid_json(self, temp_directory):
        """Test loading from invalid JSON raises JSONDecodeError."""
        agents_file = temp_directory / "invalid.json"
        with open(agents_file, "w") as f:
            f.write("not valid json")

        with pytest.raises(json.JSONDecodeError):
            load_agent_graph(agents_file)

    def test_load_agent_graph_invalid_structure(self, temp_directory):
        """Test loading from file with invalid structure raises ValueError."""
        agents_file = temp_directory / "invalid.json"
        with open(agents_file, "w") as f:
            json.dump({"invalid": "structure"}, f)

        with pytest.raises(ValueError, match="must contain 'agents' key"):
            load_agent_graph(agents_file)


class TestLoadSessionLog:
    """Tests for loading session logs."""

    def test_load_session_log_success(self, temp_directory, sample_session_json):
        """Test successfully loading a session log from JSON."""
        session_file = temp_directory / "session.json"
        with open(session_file, "w") as f:
            json.dump(sample_session_json, f)

        session = load_session_log(session_file)
        assert session.agent_id == "agent_001"
        assert session.session_id == "session_001"
        assert len(session.events) == 2

    def test_load_session_log_file_not_found(self, temp_directory):
        """Test loading from non-existent file raises FileNotFoundError."""
        session_file = temp_directory / "nonexistent.json"
        with pytest.raises(FileNotFoundError):
            load_session_log(session_file)

    def test_load_session_log_invalid_json(self, temp_directory):
        """Test loading from invalid JSON raises JSONDecodeError."""
        session_file = temp_directory / "invalid.json"
        with open(session_file, "w") as f:
            f.write("not valid json")

        with pytest.raises(json.JSONDecodeError):
            load_session_log(session_file)

    def test_load_session_log_invalid_structure(self, temp_directory):
        """Test loading from file with invalid structure raises ValueError."""
        session_file = temp_directory / "invalid.json"
        with open(session_file, "w") as f:
            json.dump({"invalid": "structure"}, f)

        with pytest.raises(ValueError, match="must contain 'agent_id' key"):
            load_session_log(session_file)


class TestSaveAgentGraph:
    """Tests for saving agent graphs."""

    def test_save_agent_graph(self, temp_directory, sample_agent_graph):
        """Test saving an agent graph to JSON."""
        agents_file = temp_directory / "agents.json"
        save_agent_graph(sample_agent_graph, agents_file)

        assert agents_file.exists()

        with open(agents_file, "r") as f:
            data = json.load(f)

        assert "agents" in data
        assert len(data["agents"]) == sample_agent_graph.agent_count


class TestSaveSessionLog:
    """Tests for saving session logs."""

    def test_save_session_log(self, temp_directory, sample_session_log):
        """Test saving a session log to JSON."""
        session_file = temp_directory / "session.json"
        save_session_log(sample_session_log, session_file)

        assert session_file.exists()

        with open(session_file, "r") as f:
            data = json.load(f)

        assert data["agent_id"] == sample_session_log.agent_id
        assert data["session_id"] == sample_session_log.session_id
