"""Agent and agent graph data models."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional, Any

from .common import AgentStatus, AgentType


@dataclass
class Agent:
    """Represents a single agent in the multi-agent system.

    Agents can have hierarchical relationships (parent-child) forming
    a tree or DAG structure.
    """

    id: str
    name: str
    type: AgentType
    status: AgentStatus
    description: str = ""
    parent_id: Optional[str] = None
    children_ids: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    @property
    def is_leaf(self) -> bool:
        """Check if this agent has no children."""
        return len(self.children_ids) == 0

    @property
    def is_root(self) -> bool:
        """Check if this agent has no parent."""
        return self.parent_id is None

    def update_status(self, new_status: AgentStatus) -> None:
        """Update the agent's status."""
        self.status = new_status
        self.updated_at = datetime.now()

    def add_child(self, child_id: str) -> None:
        """Add a child agent ID."""
        if child_id not in self.children_ids:
            self.children_ids.append(child_id)
            self.updated_at = datetime.now()

    def remove_child(self, child_id: str) -> None:
        """Remove a child agent ID."""
        if child_id in self.children_ids:
            self.children_ids.remove(child_id)
            self.updated_at = datetime.now()

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Agent":
        """Create an Agent instance from a dictionary."""
        # Handle type and status enums
        agent_type = AgentType(data.get("type", "worker"))
        agent_status = AgentStatus(data.get("status", "idle"))

        # Parse timestamps
        created_at = datetime.fromisoformat(data["created_at"]) if "created_at" in data else datetime.now()
        updated_at = datetime.fromisoformat(data["updated_at"]) if "updated_at" in data else datetime.now()

        return cls(
            id=data["id"],
            name=data["name"],
            type=agent_type,
            status=agent_status,
            description=data.get("description", ""),
            parent_id=data.get("parent_id"),
            children_ids=data.get("children_ids", []),
            metadata=data.get("metadata", {}),
            created_at=created_at,
            updated_at=updated_at,
        )

    def to_dict(self) -> Dict[str, Any]:
        """Convert Agent to dictionary for JSON serialization."""
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type.value,
            "status": self.status.value,
            "description": self.description,
            "parent_id": self.parent_id,
            "children_ids": self.children_ids,
            "metadata": self.metadata,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }


@dataclass
class AgentGraph:
    """Represents the complete agent relationship graph.

    The graph supports both tree and DAG structures.
    Agents are indexed by their ID for efficient lookup.
    """

    agents: Dict[str, Agent] = field(default_factory=dict)
    root_ids: List[str] = field(default_factory=list)

    def add_agent(self, agent: Agent) -> None:
        """Add an agent to the graph."""
        self.agents[agent.id] = agent

        # Update root list
        if agent.is_root and agent.id not in self.root_ids:
            self.root_ids.append(agent.id)
        elif not agent.is_root and agent.id in self.root_ids:
            self.root_ids.remove(agent.id)

    def get_agent(self, agent_id: str) -> Optional[Agent]:
        """Get an agent by ID."""
        return self.agents.get(agent_id)

    def get_children(self, agent_id: str) -> List[Agent]:
        """Get all children of an agent."""
        agent = self.get_agent(agent_id)
        if not agent:
            return []
        return [self.get_agent(cid) for cid in agent.children_ids if cid in self.agents]

    def get_parents(self, agent_id: str) -> List[Agent]:
        """Get all parents of an agent (supports DAG with multiple parents)."""
        parents = []
        agent = self.get_agent(agent_id)
        if not agent or not agent.parent_id:
            return parents
        parent = self.get_agent(agent.parent_id)
        if parent:
            parents.append(parent)
        return parents

    def get_all_descendants(self, agent_id: str) -> List[Agent]:
        """Get all descendants of an agent (recursive)."""
        descendants = []
        for child in self.get_children(agent_id):
            descendants.append(child)
            descendants.extend(self.get_all_descendants(child.id))
        return descendants

    def get_all_ancestors(self, agent_id: str) -> List[Agent]:
        """Get all ancestors of an agent (recursive)."""
        ancestors = []
        for parent in self.get_parents(agent_id):
            ancestors.append(parent)
            ancestors.extend(self.get_all_ancestors(parent.id))
        return ancestors

    @property
    def agent_count(self) -> int:
        """Return the total number of agents."""
        return len(self.agents)

    @property
    def root_count(self) -> int:
        """Return the number of root agents."""
        return len(self.root_ids)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AgentGraph":
        """Create an AgentGraph from a dictionary (JSON structure)."""
        graph = cls()

        # Create all agents first
        for agent_id, agent_data in data.get("agents", {}).items():
            agent = Agent.from_dict(agent_data)
            graph.add_agent(agent)

        # Set root IDs
        graph.root_ids = data.get("root_ids", [])

        return graph

    def to_dict(self) -> Dict[str, Any]:
        """Convert AgentGraph to dictionary for JSON serialization."""
        return {
            "agents": {agent_id: agent.to_dict() for agent_id, agent in self.agents.items()},
            "root_ids": self.root_ids,
        }
