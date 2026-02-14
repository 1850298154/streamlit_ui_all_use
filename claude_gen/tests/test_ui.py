"""Tests for UI components."""

from src.ui.components import StatusIndicator, MetricsDisplay, ProgressBar
from src.ui.sidebar import Sidebar
from src.ui.layout import AppLayout
from src.models.agent import Agent, AgentStatus, AgentType


class TestStatusIndicator:
    """Tests for StatusIndicator component."""

    def test_can_instantiate(self):
        """Test that StatusIndicator can be instantiated."""
        indicator = StatusIndicator()
        assert indicator is not None


class TestMetricsDisplay:
    """Tests for MetricsDisplay component."""

    def test_can_instantiate(self):
        """Test that MetricsDisplay can be instantiated."""
        display = MetricsDisplay()
        assert display is not None


class TestAgentCard:
    """Tests for AgentCard component."""

    def test_can_instantiate(self):
        """Test that AgentCard can be instantiated."""
        from src.ui.components import AgentCard

        agent = Agent(
            id="test_001",
            name="Test Agent",
            type=AgentType.WORKER,
            status=AgentStatus.RUNNING,
            description="A test agent",
        )

        # Just test instantiation, actual rendering requires Streamlit context
        card = AgentCard()
        assert card is not None


class TestProgressBar:
    """Tests for ProgressBar component."""

    def test_can_instantiate(self):
        """Test that ProgressBar can be instantiated."""
        progress = ProgressBar()
        assert progress is not None


class TestSidebar:
    """Tests for Sidebar component."""

    def test_can_instantiate(self):
        """Test that Sidebar can be instantiated."""
        sidebar = Sidebar()
        assert sidebar is not None


class TestAppLayout:
    """Tests for AppLayout component."""

    def test_can_instantiate(self):
        """Test that AppLayout can be instantiated."""
        layout = AppLayout()
        assert layout is not None


class TestOtherComponents:
    """Tests for other UI components."""

    def test_empty_state_can_instantiate(self):
        """Test that EmptyState can be instantiated."""
        from src.ui.components import EmptyState

        empty = EmptyState()
        assert empty is not None

    def test_error_display_can_instantiate(self):
        """Test that ErrorDisplay can be instantiated."""
        from src.ui.components import ErrorDisplay

        error = ErrorDisplay()
        assert error is not None

    def test_loading_spinner_can_instantiate(self):
        """Test that LoadingSpinner can be instantiated."""
        from src.ui.components import LoadingSpinner

        spinner = LoadingSpinner()
        assert spinner is not None

    def test_tabs_can_instantiate(self):
        """Test that Tabs can be instantiated."""
        from src.ui.components import Tabs

        tabs = Tabs()
        assert tabs is not None
