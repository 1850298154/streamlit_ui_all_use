"""Base class for all workspace views.

This module defines the abstract base class that all workspace view
implementations must inherit from.
"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any

from ..models.session import SessionLog


class BaseWorkspaceView(ABC):
    """Abstract base class for all workspace view implementations.

    This class defines the contract that all workspace view plugins
    must implement to work with the application.

    Implementations must provide:
    - A display name
    - A description
    - A render method that displays the session log
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the workspace view.

        Args:
            config: Optional configuration dictionary for the view.
        """
        self.config = config or {}

    @property
    @abstractmethod
    def name(self) -> str:
        """Return the display name of this view.

        Returns:
            The display name.
        """
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Return a description of this view.

        Returns:
            The description.
        """
        pass

    @abstractmethod
    def render(self, session_log: SessionLog) -> None:
        """Render the workspace view.

        Args:
            session_log: The session log to display.
        """
        pass

    def get_config(self, key: str, default: Any = None) -> Any:
        """Get a configuration value.

        Args:
            key: The configuration key.
            default: Default value if key is not found.

        Returns:
            The configuration value, or default if not found.
        """
        return self.config.get(key, default)

    def set_config(self, key: str, value: Any) -> None:
        """Set a configuration value.

        Args:
            key: The configuration key.
            value: The value to set.
        """
        self.config[key] = value
