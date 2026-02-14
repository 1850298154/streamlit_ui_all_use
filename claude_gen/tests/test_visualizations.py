"""Tests for visualization modules."""

import pytest

from src.visualizations.base import BaseVisualization
from src.visualizations.graphviz_vis import GraphvizVisualization
from src.visualizations.agraph_vis import AGraphVisualization
from src.visualizations.plotly_vis import PlotlyVisualization
from src.visualizations.common import create_visualization, VisualizationFactory
from src.models.common import VisualizationMode


class TestBaseVisualization:
    """Tests for the BaseVisualization abstract class."""

    def test_base_cannot_be_instantiated(self):
        """Test that BaseVisualization cannot be instantiated directly."""
        with pytest.raises(TypeError):
            BaseVisualization()


class TestGraphvizVisualization:
    """Tests for GraphvizVisualization."""

    def test_name(self):
        """Test name property."""
        viz = GraphvizVisualization()
        assert viz.name == "Graphviz"

    def test_description(self):
        """Test description property."""
        viz = GraphvizVisualization()
        assert viz.description == "Clean static rendering with color-coded status"

    def test_supports_click(self):
        """Test supports_click property."""
        viz = GraphvizVisualization()
        assert viz.supports_click is False

    def test_config_methods(self):
        """Test config get/set methods."""
        viz = GraphvizVisualization({"direction": "LR", "node_shape": "circle"})

        assert viz.get_config("direction") == "LR"
        assert viz.get_config("node_shape") == "circle"
        assert viz.get_config("nonexistent", "default") == "default"

        viz.set_config("direction", "TB")
        assert viz.get_config("direction") == "TB"

    def test_selection_methods(self):
        """Test selection get/set/clear methods."""
        viz = GraphvizVisualization()

        assert viz.get_selected_agent() is None

        viz.set_selected_agent("agent_001")
        assert viz.get_selected_agent() == "agent_001"

        viz.clear_selection()
        assert viz.get_selected_agent() is None


class TestAGraphVisualization:
    """Tests for AGraphVisualization."""

    def test_name(self):
        """Test name property."""
        viz = AGraphVisualization()
        assert viz.name == "Interactive Network"

    def test_description(self):
        """Test description property."""
        viz = AGraphVisualization()
        assert viz.description == "Fully interactive with pan, zoom, and click events"

    def test_supports_click(self):
        """Test supports_click property."""
        viz = AGraphVisualization()
        assert viz.supports_click is True

    def test_config_methods(self):
        """Test config get/set methods."""
        viz = AGraphVisualization({"height": "500px", "physics": True})

        assert viz.get_config("height") == "500px"
        assert viz.get_config("physics") is True


class TestPlotlyVisualization:
    """Tests for PlotlyVisualization."""

    def test_name(self):
        """Test name property."""
        viz = PlotlyVisualization()
        assert viz.name == "Plotly Network"

    def test_description(self):
        """Test description property."""
        viz = PlotlyVisualization()
        assert viz.description == "Rich interactive features with custom styling"

    def test_supports_click(self):
        """Test supports_click property."""
        viz = PlotlyVisualization()
        assert viz.supports_click is True

    def test_config_methods(self):
        """Test config get/set methods."""
        viz = PlotlyVisualization({"height": 500, "show_labels": False})

        assert viz.get_config("height") == 500
        assert viz.get_config("show_labels") is False


class TestVisualizationFactory:
    """Tests for the VisualizationFactory."""

    def test_create_graphviz(self):
        """Test creating Graphviz visualization."""
        viz = create_visualization(VisualizationMode.GRAPHVIZ)
        assert isinstance(viz, GraphvizVisualization)

    def test_create_agraph(self):
        """Test creating AGraph visualization."""
        viz = create_visualization(VisualizationMode.AGRAPH)
        assert isinstance(viz, AGraphVisualization)

    def test_create_plotly(self):
        """Test creating Plotly visualization."""
        viz = create_visualization(VisualizationMode.PLOTLY)
        assert isinstance(viz, PlotlyVisualization)

    def test_create_with_config(self):
        """Test creating visualization with config."""
        config = {"direction": "LR"}
        viz = create_visualization(VisualizationMode.GRAPHVIZ, config)
        assert viz.get_config("direction") == "LR"

    def test_create_invalid_mode(self):
        """Test creating visualization with invalid mode raises error."""
        with pytest.raises(ValueError):
            # Use a string that's not a valid mode
            create_visualization("invalid_mode")

    def test_get_available_modes(self):
        """Test getting available modes."""
        modes = VisualizationFactory.get_available_modes()
        assert len(modes) == 3
        assert VisualizationMode.GRAPHVIZ in modes
        assert VisualizationMode.AGRAPH in modes
        assert VisualizationMode.PLOTLY in modes
