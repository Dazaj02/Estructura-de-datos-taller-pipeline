"""
Array data structure for managing Execution Agents.

This module implements a fixed-size array to manage execution agents
(Ubuntu, Windows, macOS, Alpine) in the CI/CD pipeline.
"""

from typing import List, Optional
from enum import Enum


class AgentType(Enum):
    """Enumeration of available execution agent types."""

    UBUNTU = "Ubuntu"
    WINDOWS = "Windows"
    MACOS = "macOS"
    ALPINE = "Alpine"


class ExecutionAgentArray:
    """
    Array-based data structure for managing fixed execution agents.

    This class maintains a static array of available execution agents
    and tracks their current status and load.

    Attributes:
        _agents: Fixed-size array of agent types.
        _agent_status: Dictionary tracking agent status and load.
    """

    def __init__(self) -> None:
        """Initialize the execution agent array with predefined agents."""
        self._agents: List[AgentType] = [
            AgentType.UBUNTU,
            AgentType.WINDOWS,
            AgentType.MACOS,
            AgentType.ALPINE,
        ]
        self._agent_status: dict[str, dict] = {
            agent.value: {"status": "idle", "load": 0, "jobs_completed": 0}
            for agent in self._agents
        }

    def get_agents(self) -> List[str]:
        """
        Get all available agents.

        Returns:
            List of agent names.
        """
        return [agent.value for agent in self._agents]

    def get_agent_at(self, index: int) -> Optional[str]:
        """
        Get an agent at a specific index.

        Args:
            index: Index of the agent (0-3).

        Returns:
            Agent name or None if index is out of bounds.
        """
        if 0 <= index < len(self._agents):
            return self._agents[index].value
        return None

    def get_agent_status(self, agent_name: str) -> Optional[dict]:
        """
        Get the status of a specific agent.

        Args:
            agent_name: Name of the agent.

        Returns:
            Dictionary with agent status and load, or None if agent not found.
        """
        return self._agent_status.get(agent_name)

    def set_agent_status(self, agent_name: str, status: str, load: int = 0) -> bool:
        """
        Update agent status.

        Args:
            agent_name: Name of the agent.
            status: New status (idle, busy, error).
            load: Current load (0-100).

        Returns:
            True if successful, False otherwise.
        """
        if agent_name not in self._agent_status:
            return False
        self._agent_status[agent_name]["status"] = status
        self._agent_status[agent_name]["load"] = min(100, max(0, load))
        return True

    def increment_jobs_completed(self, agent_name: str) -> bool:
        """
        Increment the job count for an agent.

        Args:
            agent_name: Name of the agent.

        Returns:
            True if successful, False otherwise.
        """
        if agent_name not in self._agent_status:
            return False
        self._agent_status[agent_name]["jobs_completed"] += 1
        return True

    def get_all_status(self) -> dict:
        """
        Get status of all agents.

        Returns:
            Dictionary with all agent statuses.
        """
        return self._agent_status.copy()

    def get_size(self) -> int:
        """
        Get the size of the agent array.

        Returns:
            Number of agents in the array.
        """
        return len(self._agents)

    def reset_all_agents(self) -> None:
        """Reset all agents to idle state with zero load."""
        for agent in self._agents:
            agent_name = agent.value
            self._agent_status[agent_name]["status"] = "idle"
            self._agent_status[agent_name]["load"] = 0
