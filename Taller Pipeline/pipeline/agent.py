"""
Agent module for CI/CD Pipeline Simulator.

Represents execution agents that run build jobs.
"""

from typing import Optional
from datetime import datetime


class Agent:
    """
    Represents an execution agent.

    Attributes:
        agent_id: Unique identifier for the agent.
        agent_type: Type of agent (Ubuntu, Windows, macOS, Alpine).
        status: Current status (idle, busy, error, offline).
        current_job_id: ID of the job currently being executed.
        jobs_completed: Total jobs completed.
        cpu_load: Current CPU load percentage.
        memory_usage: Current memory usage percentage.
    """

    def __init__(self, agent_id: str, agent_type: str) -> None:
        """
        Initialize an agent.

        Args:
            agent_id: Unique agent identifier.
            agent_type: Type of agent (Ubuntu, Windows, macOS, Alpine).
        """
        self.agent_id: str = agent_id
        self.agent_type: str = agent_type
        self.status: str = "idle"
        self.current_job_id: Optional[str] = None
        self.jobs_completed: int = 0
        self.jobs_failed: int = 0
        self.cpu_load: int = 0
        self.memory_usage: int = 50  # Base memory usage
        self.created_at: datetime = datetime.now()
        self.last_heartbeat: datetime = datetime.now()

    def assign_job(self, job_id: str) -> bool:
        """
        Assign a job to the agent.

        Args:
            job_id: ID of the job to assign.

        Returns:
            True if successful, False if agent is busy.
        """
        if self.status != "idle":
            return False

        self.current_job_id = job_id
        self.status = "busy"
        self.cpu_load = 75
        self.memory_usage = 80
        return True

    def complete_job(self, success: bool = True) -> Optional[str]:
        """
        Mark the current job as complete.

        Args:
            success: Whether the job completed successfully.

        Returns:
            The completed job ID, or None if no job was being executed.
        """
        if self.current_job_id is None:
            return None

        job_id = self.current_job_id

        if success:
            self.jobs_completed += 1
        else:
            self.jobs_failed += 1

        self.current_job_id = None
        self.status = "idle"
        self.cpu_load = 0
        self.memory_usage = 50
        self.last_heartbeat = datetime.now()

        return job_id

    def set_error(self, error_message: str) -> None:
        """
        Set agent to error state.

        Args:
            error_message: Description of the error.
        """
        self.status = "error"
        self.cpu_load = 0
        self.memory_usage = 50

    def is_available(self) -> bool:
        """
        Check if agent is available for new jobs.

        Returns:
            True if agent is idle and not in error state.
        """
        return self.status == "idle"

    def get_info(self) -> dict:
        """
        Get agent information.

        Returns:
            Dictionary with agent details.
        """
        return {
            "agent_id": self.agent_id,
            "agent_type": self.agent_type,
            "status": self.status,
            "current_job_id": self.current_job_id,
            "jobs_completed": self.jobs_completed,
            "jobs_failed": self.jobs_failed,
            "cpu_load": self.cpu_load,
            "memory_usage": self.memory_usage,
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self) -> str:
        """String representation of the agent."""
        return f"Agent({self.agent_id}, {self.agent_type}, {self.status})"
