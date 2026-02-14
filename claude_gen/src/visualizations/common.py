"""Common types and factory for visualizations."""

from typing import Optional, Dict, Any

from .base import BaseVisualization
from .graphviz_vis import GraphvizVisualization
from .agraph_vis import AGraphVisualization
from .plotly_vis import PlotlyVisualization

from ..models.common import VisualizationMode


class VisualizationFactory:
    """Factory for creating visualization instances.

    This class provides a centralized way to create visualization
    instances based on the desired mode.
    """

    _visualizations: Dict[VisualizationMode, type[BaseVisualization]] = {
        VisualizationMode.GRAPHVIZ: GraphvizVisualization,
        VisualizationMode.AGRAPH: AGraphVisualization,
        VisualizationMode.PLOTLY: PlotlyVisualization,
    }

    @classmethod
    def create(
        cls,
        mode: VisualizationMode,
        config: Optional[Dict[str, Any]] = None,
    ) -> BaseVisualization:
        """Create a visualization instance.

        Args:
            mode: The visualization mode to create.
            config: Optional configuration dictionary for the visualization.

        Returns:
            An instance of the requested visualization type.

        Raises:
            ValueError: If the mode is not recognized.
        """
        viz_class = cls._visualizations.get(mode)
        if not viz_class:
            raise ValueError(f"Unknown visualization mode: {mode}")
        return viz_class(config or {})

    @classmethod
    def register(
        cls,
        mode: VisualizationMode,
        viz_class: type[BaseVisualization],
    ) -> None:
        """Register a new visualization type.

        Args:
            mode: The visualization mode to register.
            viz_class: The visualization class to associate with the mode.
        """
        cls._visualizations[mode] = viz_class

    @classmethod
    def get_available_modes(cls) -> list[VisualizationMode]:
        """Get all available visualization modes.

        Returns:
            List of available visualization modes.
        """
        return list(cls._visualizations.keys())


def create_visualization(
    mode: VisualizationMode,
    config: Optional[Dict[str, Any]] = None,
) -> BaseVisualization:
    """Create a visualization instance (convenience function).

    Args:
        mode: The visualization mode to create.
        config: Optional configuration dictionary for the visualization.

    Returns:
        An instance of the requested visualization type.
    """
    return VisualizationFactory.create(mode, config)
