"""Base class for all visualizations.

This module defines the abstract base class that all visualization
implementations must inherit from.
"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any

from ..models.agent import AgentGraph


class BaseVisualization(ABC):
    """Abstract base class for all visualization implementations.

    This class defines the contract that all visualization plugins
    must implement to work with the application.

    Implementations must provide:
    - A display name
    - A description
    - Whether click events are supported
    - A render method that returns the selected agent ID (if any)
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the visualization.

        Args:
            config: Optional configuration dictionary for the visualization.
        """
        self.config = config or {}
        self._selected_agent_id: Optional[str] = None

    @property
    @abstractmethod
    def name(self) -> str:
        """Return the display name of this visualization.

        Returns:
            The display name.
        """
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Return a description of this visualization.

        Returns:
            The description.
        """
        pass

    @property
    @abstractmethod
    def supports_click(self) -> bool:
        """Return True if this visualization supports click interactions.

        Returns:
            True if click events are supported, False otherwise.
        """
        pass

    @abstractmethod
    def render(self, graph: AgentGraph) -> Optional[str]:
        """Render the visualization.

        Args:
            graph: The agent graph to visualize.

        Returns:
            The ID of the selected agent if clicked, None otherwise.
        """
        pass

    def get_selected_agent(self) -> Optional[str]:
        """Get the currently selected agent ID.

        Returns:
            The selected agent ID, or None if no agent is selected.
        """
        return self._selected_agent_id

    def set_selected_agent(self, agent_id: str) -> None:
        """Set the currently selected agent ID.

        Args:
            agent_id: The agent ID to select.
        """
        self._selected_agent_id = agent_id

    def clear_selection(self) -> None:
        """Clear the current selection."""
        self._selected_agent_id = None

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
