"""AGraph (PyVis) visualization for agent relationships.

This module provides an interactive network graph visualization using
the streamlit-agraph library, which is based on PyVis.
"""

import streamlit as st
from streamlit_agraph import Node, Edge, Config
from typing import Optional, Dict, Any, List

from .base import BaseVisualization
from ..models.agent import AgentGraph, Agent
from ..models.common import AgentStatus, AgentType
from ..utils.color_utils import get_status_color, get_agent_type_color


class AGraphVisualization(BaseVisualization):
    """PyVis/Streamlit-AGraph based agent relationship visualization.

    This visualization provides a fully interactive network graph with
    native support for click events, pan, zoom, and drag operations.

    It uses hierarchical layout for DAG structures and supports
    force-directed physics simulation.
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the AGraph visualization.

        Args:
            config: Optional configuration. Supports:
                - height: Graph height in px, default "400px"
                - directed: Whether edges are directed, default True
                - physics: Enable physics simulation, default False
                - show_labels: Show agent names as labels, default True
                - instance_id: Unique ID for stateful components
        """
        super().__init__(config)
        self._graph_height = self.get_config("height", "400px")
        self._directed = self.get_config("directed", True)
        self._physics = self.get_config("physics", False)
        self._show_labels = self.get_config("show_labels", True)
        self._instance_id = self.get_config("instance_id", "default")

    @property
    def name(self) -> str:
        """Return the display name."""
        return "Interactive Network"

    @property
    def description(self) -> str:
        """Return the description."""
        return "Fully interactive with pan, zoom, and click events"

    @property
    def supports_click(self) -> bool:
        """AGraph supports native click events."""
        return True

    def render(self, graph: AgentGraph) -> Optional[str]:
        """Render the interactive network graph.

        This implementation uses streamlit-agraph which supports
        click events through the return value.

        Args:
            graph: The agent graph to visualize.

        Returns:
            The selected agent ID if clicked, None otherwise.
        """
        # Create nodes
        nodes: List[Node] = []
        for agent in graph.agents.values():
            is_selected = self._selected_agent_id == agent.id

            node = Node(
                id=agent.id,
                label=agent.name if self._show_labels else agent.id,
                size=30 if is_selected else 25,
                color={
                    "background": get_status_color(agent.status),
                    "border": get_agent_type_color(agent.type),
                },
                shape="box",
                font={"color": "#000000", "size": 14 if is_selected else 12},
                borderWidth=3 if is_selected else 2,
                title=f"{agent.name}\nType: {agent.type.value}\nStatus: {agent.status.value}",
            )
            nodes.append(node)

        # Create edges
        edges: List[Edge] = []
        for agent in graph.agents.values():
            for child_id in agent.children_ids:
                if child_id in graph.agents:
                    child = graph.agents[child_id]
                    edge_color = "#FF6B6B" if child.status == AgentStatus.ERROR else "#888888"
                    edge = Edge(
                        source=agent.id,
                        target=child_id,
                        color=edge_color,
                        width=2,
                        arrows="to" if self._directed else None,
                    )
                    edges.append(edge)

        # Configure the graph
        config = Config(
            width="100%",
            height=self._graph_height,
            directed=self._directed,
            physics=self._physics,
            hierarchical={
                "enabled": True,
                "sortMethod": "directed",
                "levelSeparation": 200,
                "nodeSpacing": 150,
                "treeSpacing": 200,
            }
            if self._directed
            else None,
            interaction={
                "hover": True,
                "zoomView": True,
                "dragView": True,
                "selectable": True,
                "multiselect": False,
            },
        )

        # Import AGraph here to avoid import errors if not installed
        try:
            from streamlit_agraph import agraph as  AGraph
        except ImportError:
            st.error("streamlit-agraph package is required for this visualization. "
                     "Please install it with: pip install streamlit-agraph")
            return None

        # Create and render the AGraph
        agraph = AGraph(
            nodes=nodes,
            edges=edges,
            config=config,
            # key=f"agraph_{self._instance_id}", # m没有这个字段
        )

        # Get the return value which contains clicked node information
        # return_value = agraph.render()

        # # Process click events
        # # The return_value is a dict containing the clicked node ID
        # if return_value:
        #     if isinstance(return_value, dict):
        #         if "clickedNode" in return_value:
        #             clicked_id = return_value["clickedNode"]
        #             if clicked_id:
        #                 self._selected_agent_id = clicked_id
        #         elif "selectedNodes" in return_value:
        #             selected_nodes = return_value["selectedNodes"]
        #             if selected_nodes and len(selected_nodes) > 0:
        #                 self._selected_agent_id = selected_nodes[0]
        #     elif isinstance(return_value, str):
        #         # Some versions return just the node ID as a string
        #         self._selected_agent_id = return_value

        return self._selected_agent_id
