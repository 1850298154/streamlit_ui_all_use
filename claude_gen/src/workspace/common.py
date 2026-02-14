"""Common types and factory for workspace views."""

from typing import Optional, Dict, Any

from .base import BaseWorkspaceView
from .expander_view import ExpanderView
from .chat_view import ChatView
from .table_view import TableView
from .markdown_view import MarkdownView

from ..models.common import WorkspaceViewMode


class WorkspaceViewFactory:
    """Factory for creating workspace view instances.

    This class provides a centralized way to create workspace view
    instances based on the desired mode.
    """

    _views: Dict[WorkspaceViewMode, type[BaseWorkspaceView]] = {
        WorkspaceViewMode.EXPANDER: ExpanderView,
        WorkspaceViewMode.CHAT: ChatView,
        WorkspaceViewMode.TABLE: TableView,
        WorkspaceViewMode.MARKDOWN: MarkdownView,
    }

    @classmethod
    def create(
        cls,
        mode: WorkspaceViewMode,
        config: Optional[Dict[str, Any]] = None,
    ) -> BaseWorkspaceView:
        """Create a workspace view instance.

        Args:
            mode: The workspace view mode to create.
            config: Optional configuration dictionary for the view.

        Returns:
            An instance of the requested view type.

        Raises:
            ValueError: If the mode is not recognized.
        """
        view_class = cls._views.get(mode)
        if not view_class:
            raise ValueError(f"Unknown workspace view mode: {mode}")
        return view_class(config or {})

    @classmethod
    def register(
        cls,
        mode: WorkspaceViewMode,
        view_class: type[BaseWorkspaceView],
    ) -> None:
        """Register a new workspace view type.

        Args:
            mode: The workspace view mode to register.
            view_class: The view class to associate with the mode.
        """
        cls._views[mode] = view_class

    @classmethod
    def get_available_modes(cls) -> list[WorkspaceViewMode]:
        """Get all available workspace view modes.

        Returns:
            List of available workspace view modes.
        """
        return list(cls._views.keys())


def create_workspace_view(
    mode: WorkspaceViewMode,
    config: Optional[Dict[str, Any]] = None,
) -> BaseWorkspaceView:
    """Create a workspace view instance (convenience function).

    Args:
        mode: The workspace view mode to create.
        config: Optional configuration dictionary for the view.

    Returns:
        An instance of the requested view type.
    """
    return WorkspaceViewFactory.create(mode, config)
