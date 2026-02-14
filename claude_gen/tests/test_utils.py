"""Tests for utility modules."""

from datetime import datetime, timedelta

from src.utils.color_utils import (
    get_status_color,
    get_agent_type_color,
    get_event_color,
    get_status_color_with_alpha,
    get_status_badge_style,
)
from src.utils.formatters import (
    format_timestamp,
    format_event_content,
    format_duration,
    format_token_count,
    truncate_text,
    format_json,
    format_code_block,
    format_inline_code,
)
from src.models.agent import AgentStatus, AgentType
from src.models.session import Event, EventType


class TestColorUtils:
    """Tests for color utility functions."""

    def test_get_status_color(self):
        """Test getting status colors."""
        assert get_status_color(AgentStatus.IDLE) == "#E0E0E0"
        assert get_status_color(AgentStatus.RUNNING) == "#4CAF50"
        assert get_status_color(AgentStatus.ERROR) == "#F44336"
        assert get_status_color(AgentStatus.COMPLETED) == "#2196F3"
        assert get_status_color(AgentStatus.PAUSED) == "#FF9800"

    def test_get_agent_type_color(self):
        """Test getting agent type colors."""
        assert get_agent_type_color(AgentType.ORCHESTRATOR) == "#FF6B6B"
        assert get_agent_type_color(AgentType.WORKER) == "#45B7D1"
        assert get_agent_type_color(AgentType.RESEARCHER) == "#96CEB4"

    def test_get_event_color(self):
        """Test getting event colors."""
        assert get_event_color(EventType.AGENT_START) == "#4CAF50"
        assert get_event_color(EventType.LLM_CALL) == "#9C27B0"
        assert get_event_color(EventType.TOOL_CALL) == "#FF9800"
        assert get_event_color(EventType.ERROR) == "#F44336"

    def test_get_status_color_with_alpha(self):
        """Test getting status color with alpha."""
        color = get_status_color_with_alpha(AgentStatus.RUNNING, 0.5)
        assert "rgba" in color
        assert "0.5" in color

    def test_get_status_badge_style(self):
        """Test getting status badge style."""
        style = get_status_badge_style(AgentStatus.RUNNING)
        assert "backgroundColor" in style
        assert "color" in style
        assert style["backgroundColor"] == "#4CAF50"


class TestFormatters:
    """Tests for formatter functions."""

    def test_format_timestamp(self):
        """Test formatting timestamp."""
        dt = datetime(2025, 2, 11, 10, 30, 45, 123456)
        result = format_timestamp(dt)
        assert "2025-02-11" in result
        assert "10:30:45" in result
        assert "123" in result  # Milliseconds

    def test_format_event_content_simple(self):
        """Test formatting simple event content."""
        event = Event(
            id="evt_001",
            type=EventType.INFO,
            timestamp=datetime.now(),
            content="Simple message",
        )
        result = format_event_content(event)
        assert "Simple message" in result

    def test_format_event_content_with_tool_args(self):
        """Test formatting event with tool arguments."""
        event = Event(
            id="evt_001",
            type=EventType.TOOL_CALL,
            timestamp=datetime.now(),
            content="Calling tool",
            tool_args={"query": "test", "limit": 10},
        )
        result = format_event_content(event)
        assert "Arguments" in result

    def test_format_duration(self):
        """Test formatting duration."""
        assert format_duration(0.5) == "500ms"
        assert format_duration(5.0) == "5.0s"
        assert format_duration(120.0) == "2.0m"
        assert format_duration(7200.0) == "2.0h"
        assert format_duration(None) == "N/A"

    def test_format_token_count(self):
        """Test formatting token count."""
        assert format_token_count(100) == "100"
        assert format_token_count(1500) == "1.5K"
        assert format_token_count(1500000) == "1.5M"
        assert format_token_count(None) == "N/A"

    def test_truncate_text(self):
        """Test truncating text."""
        short = "short"
        assert truncate_text(short, 100) == short

        long = "a" * 200
        truncated = truncate_text(long, 50)
        assert len(truncated) <= 53  # 50 + "..."
        assert "..." in truncated

    def test_format_json(self):
        """Test formatting JSON."""
        data = {"key": "value", "number": 42}
        result = format_json(data)
        assert "key" in result
        assert "value" in result
        assert "number" in result
        assert "42" in result

    def test_format_code_block(self):
        """Test formatting code block."""
        code = "print('hello')"
        result = format_code_block(code, "python")
        assert "```python" in result
        assert "print('hello')" in result

    def test_format_code_block_no_language(self):
        """Test formatting code block without language."""
        code = "test code"
        result = format_code_block(code)
        assert "```" in result
        assert "test code" in result

    def test_format_inline_code(self):
        """Test formatting inline code."""
        code = "variable"
        result = format_inline_code(code)
        assert result == "`variable`"
