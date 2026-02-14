"""Graphviz-based visualization for agent relationships.

This module provides a Graphviz-based visualization that uses
static rendering with color-coded status indicators. Since Graphviz
doesn't support native click events in Streamlit, we use a radio
button workaround for agent selection.
"""

import graphviz
import streamlit as st
from typing import Optional, Dict, Any

from .base import BaseVisualization
from ..models.agent import AgentGraph, Agent
from ..models.common import AgentStatus, AgentType
from ..utils.color_utils import get_status_color, get_agent_type_color


class GraphvizVisualization(BaseVisualization):
    """Graphviz-based agent relationship visualization.

    This visualization uses the Graphviz DOT language for clean,
    static rendering. It supports various layout directions and
    color-coded status indicators.

    Note: Graphviz does not support click events natively in Streamlit.
    This implementation uses a workaround with radio buttons to enable
    agent selection.
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the Graphviz visualization.

        Args:
            config: Optional configuration. Supports:
                - direction: Graph direction (TB, LR, BT, RL), default "TB"
                - node_shape: Node shape, default "box"
                - show_labels: Show agent names as labels, default True
                - instance_id: Unique ID for stateful components
        """
        super().__init__(config)
        self._graph_direction = self.get_config("direction", "TB")  # TB, LR, BT, RL
        self._node_shape = self.get_config("node_shape", "box")
        self._show_labels = self.get_config("show_labels", True)
        self._instance_id = self.get_config("instance_id", "default")

    @property
    def name(self) -> str:
        """Return the display name."""
        return "Graphviz"

    @property
    def description(self) -> str:
        """Return the description."""
        return "Clean static rendering with color-coded status"

    @property
    def supports_click(self) -> bool:
        """Graphviz doesn't support click in Streamlit."""
        return False

    def render(self, graph: AgentGraph) -> Optional[str]:
        """Render the Graphviz visualization.

        Since Graphviz doesn't support click events, we use a workaround:
        generate a radio button group with all agent IDs that users can
        use to select an agent.

        Args:
            graph: The agent graph to visualize.

        Returns:
            The selected agent ID, or None if no agent is selected.
        """
        # Generate radio buttons for selection (workaround for click events)
        agent_options = {f"{a.id}: {a.name}": a.id for a in graph.agents.values()}

        if agent_options:
            selected_label = st.radio(
                "Select Agent (Graphviz workaround):",
                options=list(agent_options.keys()),
                key=f"graphviz_radio_{self._instance_id}",
                label_visibility="collapsed",
                horizontal=False,
                index=None,
            )

            if selected_label:
                self._selected_agent_id = agent_options[selected_label]

        # Build the Graphviz dot graph
        dot = graphviz.Digraph(
            name="agent_graph",
            graph_attr={
                "rankdir": self._graph_direction,
                "bgcolor": "transparent",
                "splines": "ortho",
                "nodesep": "0.6",
                "ranksep": "0.8",
            },
            node_attr={
                "shape": self._node_shape,
                "fontname": "Arial, Helvetica, sans-serif",
                "fontsize": "10",
                "fontcolor": "#000000",
            },
            edge_attr={
                "fontname": "Arial, Helvetica, sans-serif",
                "fontsize": "9",
                "fontcolor": "#666666",
            },
        )

        # Add nodes for each agent
        for agent in graph.agents.values():
            fill_color = get_status_color(agent.status)
            border_color = get_agent_type_color(agent.type)

            node_attrs = {
                "fillcolor": fill_color,
                "color": border_color,
                "style": "filled,rounded",
                "penwidth": "3" if self._selected_agent_id == agent.id else "1.5",
            }

            label = agent.name if self._show_labels else agent.id

            dot.node(agent.id, label, **node_attrs)

        # Add edges for parent-child relationships
        for agent in graph.agents.values():
            for child_id in agent.children_ids:
                if child_id in graph.agents:
                    child = graph.agents[child_id]
                    edge_style = "dashed" if child.status == AgentStatus.ERROR else "solid"
                    dot.edge(agent.id, child_id, style=edge_style)

        # Render the graph
        st.graphviz_chart(dot, use_container_width=True)

        return self._selected_agent_id
