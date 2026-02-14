"""Plotly-based visualization for agent relationships.

This module provides an interactive network graph visualization using
Plotly, with support for click events through Streamlit's event_data
callback system.
"""

import streamlit as st
import plotly.graph_objects as go
from typing import Optional, Dict, Any, List, Tuple

from .base import BaseVisualization
from ..models.agent import AgentGraph, Agent
from ..models.common import AgentStatus, AgentType
from ..utils.color_utils import get_status_color, get_agent_type_color


class PlotlyVisualization(BaseVisualization):
    """Plotly network graph visualization.

    This visualization uses Plotly's Scatter traces for nodes and lines
    for edges. It supports click events through Streamlit's event_data
    callback system.

    It implements a custom tree layout algorithm for node positioning.
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the Plotly visualization.

        Args:
            config: Optional configuration. Supports:
                - height: Graph height in pixels, default 400
                - show_labels: Show agent names, default True
                - node_size_base: Base node size, default 20
                - node_size_selected: Selected node size, default 30
                - instance_id: Unique ID for stateful components
        """
        super().__init__(config)
        self._graph_height = self.get_config("height", 400)
        self._show_labels = self.get_config("show_labels", True)
        self._node_size_base = self.get_config("node_size_base", 20)
        self._node_size_selected = self.get_config("node_size_selected", 30)
        self._instance_id = self.get_config("instance_id", "default")

        # Cache for node positions to avoid recalculating on each render
        self._node_positions: Dict[str, Tuple[float, float]] = {}

    @property
    def name(self) -> str:
        """Return the display name."""
        return "Plotly Network"

    @property
    def description(self) -> str:
        """Return the description."""
        return "Rich interactive features with custom styling"

    @property
    def supports_click(self) -> bool:
        """Plotly supports click events through event_data."""
        return True

    def render(self, graph: AgentGraph) -> Optional[str]:
        """Render the Plotly network graph.

        Click event handling:
        - Uses st.plotly_chart with on_select="rerun"
        - The callback updates session state with selected node
        - Returns the selected agent ID

        Args:
            graph: The agent graph to visualize.

        Returns:
            The selected agent ID if clicked, None otherwise.
        """
        # Calculate node positions using tree layout
        node_positions = self._calculate_positions(graph)
        self._node_positions = node_positions

        # Create the figure
        fig = go.Figure()

        # Add edges as traces
        edge_x: List[float] = []
        edge_y: List[float] = []

        for agent in graph.agents.values():
            for child_id in agent.children_ids:
                if child_id in graph.agents:
                    child = graph.agents[child_id]
                    edge_x.extend([node_positions[agent.id][0], node_positions[child.id][0], None])
                    edge_y.extend([node_positions[agent.id][1], node_positions[child.id][1], None])

        fig.add_trace(
            go.Scatter(
                x=edge_x,
                y=edge_y,
                mode="lines",
                line=dict(color="#888888", width=2),
                hoverinfo="none",
                showlegend=False,
            )
        )

        # Add nodes as a single trace with markers
        x_coords = [node_positions[aid][0] for aid in graph.agents if aid in node_positions]
        y_coords = [node_positions[aid][1] for aid in graph.agents if aid in node_positions]
        colors = [get_status_color(graph.agents[aid].status) for aid in graph.agents if aid in node_positions]
        border_colors = [get_agent_type_color(graph.agents[aid].type) for aid in graph.agents if aid in node_positions]
        sizes = [
            self._node_size_selected if aid == self._selected_agent_id else self._node_size_base
            for aid in graph.agents if aid in node_positions
        ]
        labels = [graph.agents[aid].name if self._show_labels else "" for aid in graph.agents if aid in node_positions]
        hover_texts = [
            f"<b>{graph.agents[aid].name}</b><br>"
            f"ID: {aid}<br>"
            f"Type: {graph.agents[aid].type.value}<br>"
            f"Status: {graph.agents[aid].status.value}"
            for aid in graph.agents if aid in node_positions
        ]
        customdata = list(graph.agents.keys())

        fig.add_trace(
            go.Scatter(
                x=x_coords,
                y=y_coords,
                mode="markers+text",
                marker=dict(
                    size=sizes,
                    color=colors,
                    line=dict(width=3, color=border_colors),
                    symbol="square",
                ),
                text=labels,
                textposition="bottom center",
                textfont=dict(size=10, color="#333333"),
                hovertemplate="%{hovertext}<extra></extra>",
                hovertext=hover_texts,
                customdata=customdata,
                showlegend=False,
            )
        )

        # Configure layout
        fig.update_layout(
            title="Agent Relationships",
            showlegend=False,
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-10, 10]),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-10, 10]),
            height=self._graph_height,
            hovermode="closest",
            margin=dict(l=20, r=20, t=40, b=20),
            clickmode="event+select",
        )

        # Render with click callback
        event_data = st.plotly_chart(
            fig,
            on_select="rerun",
            use_container_width=True,
            key=f"plotly_{self._instance_id}",
        )

        # Process click events
        # Streamlit's event_data contains selection information
        if event_data and isinstance(event_data, dict):
            if "selection" in event_data:
                selection = event_data["selection"]
                if selection and "point_indices" in selection:
                    point_indices = selection["point_indices"]
                    if point_indices and len(point_indices) > 0:
                        idx = point_indices[0]
                        if 0 <= idx < len(customdata):
                            agent_id = customdata[idx]
                            self._selected_agent_id = agent_id

        return self._selected_agent_id

    def _calculate_positions(self, graph: AgentGraph) -> Dict[str, Tuple[float, float]]:
        """Calculate node positions for tree layout.

        Uses a simple tree layout algorithm that:
        1. Places root nodes at the top (y=0)
        2. Distributes children horizontally
        3. Places each level below its parent

        Args:
            graph: The agent graph.

        Returns:
            Dictionary mapping agent IDs to (x, y) position tuples.
        """
        positions: Dict[str, Tuple[float, float]] = {}

        def assign_positions(
            agent_id: str, level: int, offset: float, sibling_index: int, total_siblings: int
        ) -> float:
            """Recursively assign positions to agents.

            Returns the width used by this subtree.
            """
            agent = graph.get_agent(agent_id)
            if not agent:
                return 0

            # Calculate position based on level and offset
            x = offset
            y = -level * 2  # Flip so root is at top
            positions[agent_id] = (x, y)

            # Assign positions to children
            children = graph.get_children(agent_id)
            num_children = len(children)

            if num_children == 0:
                return 2  # Width for a leaf node

            # Distribute children horizontally
            child_width = 2
            total_width = num_children * child_width
            start_offset = offset - total_width / 2 + child_width / 2

            current_offset = start_offset
            for i, child in enumerate(children):
                child_width = assign_positions(child.id, level + 1, current_offset, i, num_children)
                current_offset += child_width

            return total_width

        # Start with root nodes
        root_offset = 0
        for i, root_id in enumerate(graph.root_ids):
            width = assign_positions(root_id, 0, root_offset, i, len(graph.root_ids))
            root_offset += width + 4  # Space between multiple root nodes

        return positions
