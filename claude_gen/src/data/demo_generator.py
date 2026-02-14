"""Demo data generator for the multi-agent visualization application.

This module provides functions to generate sample agent graphs and session logs
for testing and demonstration purposes.
"""

import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Any, List

from ..models.agent import Agent, AgentGraph, AgentStatus, AgentType
from ..models.session import Event, EventType, SessionLog
from .loader import save_agent_graph, save_session_log


def generate_agent_graph() -> AgentGraph:
    """Generate a sample agent graph with DAG structure.

    Creates a realistic multi-agent system with:
    - An orchestrator agent at the root
    - Research and code agents as children
    - Worker agents as leaves

    Returns:
        AgentGraph instance with sample agents.
    """
    graph = AgentGraph()

    # Create orchestrator (root)
    orchestrator = Agent(
        id="agent_001",
        name="Orchestrator",
        type=AgentType.ORCHESTRATOR,
        status=AgentStatus.RUNNING,
        description="Main coordination agent that delegates tasks to sub-agents",
        parent_id=None,
        children_ids=["agent_002", "agent_003"],
        metadata={"priority": "high", "timeout": 300},
    )
    graph.add_agent(orchestrator)

    # Create research agent
    research_agent = Agent(
        id="agent_002",
        name="Research Agent",
        type=AgentType.RESEARCHER,
        status=AgentStatus.RUNNING,
        description="Handles research and information gathering tasks",
        parent_id="agent_001",
        children_ids=["agent_004", "agent_005"],
        metadata={"specialty": "web_search", "max_results": 10},
    )
    graph.add_agent(research_agent)

    # Create code agent
    code_agent = Agent(
        id="agent_003",
        name="Code Agent",
        type=AgentType.CODER,
        status=AgentStatus.COMPLETED,
        description="Handles coding and code review tasks",
        parent_id="agent_001",
        children_ids=[],
        metadata={"language": "python", "framework": "streamlit"},
    )
    graph.add_agent(code_agent)

    # Create web search worker
    web_worker = Agent(
        id="agent_004",
        name="Web Search Worker",
        type=AgentType.WORKER,
        status=AgentStatus.IDLE,
        description="Performs web searches and extracts information",
        parent_id="agent_002",
        children_ids=[],
        metadata={"search_engine": "default", "max_pages": 5},
    )
    graph.add_agent(web_worker)

    # Create data analysis worker
    data_worker = Agent(
        id="agent_005",
        name="Data Analysis Worker",
        type=AgentType.WORKER,
        status=AgentStatus.ERROR,
        description="Analyzes collected data and generates reports",
        parent_id="agent_002",
        children_ids=[],
        metadata={"error": "Connection timeout after 30s"},
    )
    graph.add_agent(data_worker)

    # Create supervisor
    supervisor = Agent(
        id="agent_006",
        name="Supervisor",
        type=AgentType.SUPERVISOR,
        status=AgentStatus.PAUSED,
        description="Monitors and manages worker agent performance",
        parent_id="agent_001",
        children_ids=[],
        metadata={"monitoring_interval": 60},
    )
    graph.add_agent(supervisor)

    return graph


def generate_session_log(agent_id: str, agent_name: str) -> SessionLog:
    """Generate a sample session log for an agent.

    Creates realistic event sequences including LLM calls, tool invocations,
    and various status updates.

    Args:
        agent_id: The ID of the agent.
        agent_name: The name of the agent.

    Returns:
        SessionLog instance with sample events.
    """
    session = SessionLog(
        agent_id=agent_id,
        session_id=f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
    )

    start_time = datetime.now() - timedelta(minutes=5)

    # Agent start event
    session.add_event(
        Event(
            id=f"evt_{agent_id}_001",
            type=EventType.AGENT_START,
            timestamp=start_time,
            content=f"{agent_name} agent started",
            metadata={"start_reason": "task_assignment"},
        )
    )

    # LLM call
    session.add_event(
        Event(
            id=f"evt_{agent_id}_002",
            type=EventType.LLM_CALL,
            timestamp=start_time + timedelta(seconds=2),
            content="Analyze the task requirements and create an execution plan",
            model="gpt-4o",
            prompt_tokens=150,
            completion_tokens=None,
            metadata={"temperature": 0.7, "max_tokens": 500},
        )
    )

    # LLM response
    session.add_event(
        Event(
            id=f"evt_{agent_id}_003",
            type=EventType.LLM_RESPONSE,
            timestamp=start_time + timedelta(seconds=5),
            content="Task analysis complete. I will: 1) Gather requirements, 2) Analyze data, 3) Generate report.",
            model="gpt-4o",
            prompt_tokens=150,
            completion_tokens=45,
            metadata={"finish_reason": "stop"},
        )
    )

    # Tool call
    session.add_event(
        Event(
            id=f"evt_{agent_id}_004",
            type=EventType.TOOL_CALL,
            timestamp=start_time + timedelta(seconds=7),
            content="Executing data gathering tool",
            tool_name="gather_data",
            tool_args={"query": "market analysis", "limit": 10},
            tool_result=None,
            metadata={"tool_version": "1.0"},
        )
    )

    # Tool result
    session.add_event(
        Event(
            id=f"evt_{agent_id}_005",
            type=EventType.TOOL_RESULT,
            timestamp=start_time + timedelta(seconds=10),
            content="Data gathering completed successfully",
            tool_name="gather_data",
            tool_args=None,
            tool_result={"status": "success", "records": 10, "execution_time_ms": 2500},
            metadata={},
        )
    )

    # Info event
    session.add_event(
        Event(
            id=f"evt_{agent_id}_006",
            type=EventType.INFO,
            timestamp=start_time + timedelta(seconds=12),
            content="Processing gathered data and preparing analysis",
            metadata={"records_processed": 10},
        )
    )

    # Second LLM call
    session.add_event(
        Event(
            id=f"evt_{agent_id}_007",
            type=EventType.LLM_CALL,
            timestamp=start_time + timedelta(seconds=15),
            content="Generate analysis report based on gathered data",
            model="gpt-4o",
            prompt_tokens=300,
            completion_tokens=None,
            metadata={"temperature": 0.5, "max_tokens": 1000},
        )
    )

    # Second LLM response
    session.add_event(
        Event(
            id=f"evt_{agent_id}_008",
            type=EventType.LLM_RESPONSE,
            timestamp=start_time + timedelta(seconds=18),
            content="## Market Analysis Report\n\nBased on the gathered data, we observe:\n\n1. Market growth: 15% YoY\n2. Key competitors: 3 major players\n3. Opportunities: Emerging markets in Asia-Pacific",
            model="gpt-4o",
            prompt_tokens=300,
            completion_tokens=85,
            metadata={"finish_reason": "stop"},
        )
    )

    # Another tool call for data analysis
    session.add_event(
        Event(
            id=f"evt_{agent_id}_009",
            type=EventType.TOOL_CALL,
            timestamp=start_time + timedelta(seconds=20),
            content="Calculating statistics",
            tool_name="calculate_stats",
            tool_args={"data": [10, 20, 30, 40, 50], "operation": "average"},
            tool_result=None,
            metadata={},
        )
    )

    # Tool result
    session.add_event(
        Event(
            id=f"evt_{agent_id}_010",
            type=EventType.TOOL_RESULT,
            timestamp=start_time + timedelta(seconds=21),
            content="Statistics calculation completed",
            tool_name="calculate_stats",
            tool_args=None,
            tool_result={"average": 30.0, "sum": 150, "count": 5},
            metadata={},
        )
    )

    # Agent end event
    session.add_event(
        Event(
            id=f"evt_{agent_id}_011",
            type=EventType.AGENT_END,
            timestamp=start_time + timedelta(minutes=2),
            content=f"{agent_name} agent completed successfully",
            metadata={
                "completion_reason": "task_completed",
                "total_duration_ms": 120000,
            },
        )
    )

    # Mark session as completed
    session.complete()

    return session


def generate_demo_data(data_dir: Path = Path("data")) -> None:
    """Generate and save all demo data files.

    Creates:
    - data/agents.json: Agent relationship graph
    - data/sessions/*.json: Individual session logs for each agent

    Args:
        data_dir: Directory to save the demo data files. Defaults to "data".
    """
    data_dir = Path(data_dir)
    sessions_dir = data_dir / "sessions"

    # Create directories if they don't exist
    sessions_dir.mkdir(parents=True, exist_ok=True)

    # Generate and save agent graph
    graph = generate_agent_graph()
    save_agent_graph(graph, data_dir / "agents.json")
    print(f"Generated agent graph: {data_dir / 'agents.json'}")

    # Generate and save session logs for each agent
    for agent in graph.agents.values():
        session = generate_session_log(agent.id, agent.name)
        session_file = sessions_dir / f"{agent.id}.json"
        save_session_log(session, session_file)
        print(f"Generated session log: {session_file}")

    print(f"\nDemo data generation complete!")
    print(f"  - Agents: {graph.agent_count}")
    print(f"  - Sessions: {graph.agent_count}")


if __name__ == "__main__":
    # Generate demo data when run as a script
    generate_demo_data()
