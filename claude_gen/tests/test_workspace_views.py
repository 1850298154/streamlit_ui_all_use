"""Tests for workspace view modules."""

import pytest

from src.workspace.base import BaseWorkspaceView
from src.workspace.expander_view import ExpanderView
from src.workspace.chat_view import ChatView
from src.workspace.table_view import TableView
from src.workspace.markdown_view import MarkdownView
from src.workspace.common import create_workspace_view, WorkspaceViewFactory
from src.models.common import WorkspaceViewMode


class TestBaseWorkspaceView:
    """Tests for the BaseWorkspaceView abstract class."""

    def test_base_cannot_be_instantiated(self):
        """Test that BaseWorkspaceView cannot be instantiated directly."""
        with pytest.raises(TypeError):
            BaseWorkspaceView()


class TestExpanderView:
    """Tests for ExpanderView."""

    def test_name(self):
        """Test name property."""
        view = ExpanderView()
        assert view.name == "Collapsible Panels"

    def test_description(self):
        """Test description property."""
        view = ExpanderView()
        assert view.description == "Expandable sections for each event type"

    def test_config_methods(self):
        """Test config get/set methods."""
        view = ExpanderView({"group_by_type": False, "show_timestamps": False})

        assert view.get_config("group_by_type") is False
        assert view.get_config("show_timestamps") is False


class TestChatView:
    """Tests for ChatView."""

    def test_name(self):
        """Test name property."""
        view = ChatView()
        assert view.name == "Chat Flow"

    def test_description(self):
        """Test description property."""
        view = ChatView()
        assert view.description == "Conversation-style message display"

    def test_config_methods(self):
        """Test config get/set methods."""
        view = ChatView({"group_llm_calls": False, "show_timestamps": False})

        assert view.get_config("group_llm_calls") is False
        assert view.get_config("show_timestamps") is False


class TestTableView:
    """Tests for TableView."""

    def test_name(self):
        """Test name property."""
        view = TableView()
        assert view.name == "Table View"

    def test_description(self):
        """Test description property."""
        view = TableView()
        assert view.description == "Tabular display of all events"

    def test_config_methods(self):
        """Test config get/set methods."""
        view = TableView({"show_all_columns": True, "max_content_length": 500})

        assert view.get_config("show_all_columns") is True
        assert view.get_config("max_content_length") == 500


class TestMarkdownView:
    """Tests for MarkdownView."""

    def test_name(self):
        """Test name property."""
        view = MarkdownView()
        assert view.name == "Markdown View"

    def test_description(self):
        """Test description property."""
        view = MarkdownView()
        assert view.description == "Clean document-style rendering"

    def test_config_methods(self):
        """Test config get/set methods."""
        view = MarkdownView({"show_timestamps": False, "include_headers": False})

        assert view.get_config("show_timestamps") is False
        assert view.get_config("include_headers") is False


class TestWorkspaceViewFactory:
    """Tests for the WorkspaceViewFactory."""

    def test_create_expander(self):
        """Test creating ExpanderView."""
        view = create_workspace_view(WorkspaceViewMode.EXPANDER)
        assert isinstance(view, ExpanderView)

    def test_create_chat(self):
        """Test creating ChatView."""
        view = create_workspace_view(WorkspaceViewMode.CHAT)
        assert isinstance(view, ChatView)

    def test_create_table(self):
        """Test creating TableView."""
        view = create_workspace_view(WorkspaceViewMode.TABLE)
        assert isinstance(view, TableView)

    def test_create_markdown(self):
        """Test creating MarkdownView."""
        view = create_workspace_view(WorkspaceViewMode.MARKDOWN)
        assert isinstance(view, MarkdownView)

    def test_create_with_config(self):
        """Test creating view with config."""
        config = {"group_by_type": False}
        view = create_workspace_view(WorkspaceViewMode.EXPANDER, config)
        assert view.get_config("group_by_type") is False

    def test_create_invalid_mode(self):
        """Test creating view with invalid mode raises error."""
        with pytest.raises(ValueError):
            create_workspace_view("invalid_mode")

    def test_get_available_modes(self):
        """Test getting available modes."""
        modes = WorkspaceViewFactory.get_available_modes()
        assert len(modes) == 4
        assert WorkspaceViewMode.EXPANDER in modes
        assert WorkspaceViewMode.CHAT in modes
        assert WorkspaceViewMode.TABLE in modes
        assert WorkspaceViewMode.MARKDOWN in modes
