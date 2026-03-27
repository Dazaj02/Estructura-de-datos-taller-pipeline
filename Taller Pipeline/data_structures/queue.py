"""
Queue data structure for managing Build Jobs.

This module implements a FIFO (First-In, First-Out) queue to manage
incoming build jobs in the CI/CD pipeline.
"""

from typing import Optional, List
from datetime import datetime


class BuildJob:
    """
    Represents a build job in the CI/CD pipeline.

    Attributes:
        job_id: Unique identifier for the job.
        project_name: Name of the project being built.
        status: Current status of the job.
        created_at: Timestamp when job was created.
        agent: The execution agent assigned to this job.
    """

    def __init__(
        self,
        job_id: str,
        project_name: str,
        branch: str = "main",
        commit_hash: str = "",
    ) -> None:
        """
        Initialize a build job.

        Args:
            job_id: Unique identifier.
            project_name: Name of the project.
            branch: Git branch to build.
            commit_hash: Git commit hash.
        """
        self.job_id: str = job_id
        self.project_name: str = project_name
        self.branch: str = branch
        self.commit_hash: str = commit_hash
        self.status: str = "pending"
        self.created_at: datetime = datetime.now()
        self.started_at: Optional[datetime] = None
        self.completed_at: Optional[datetime] = None
        self.agent: Optional[str] = None
        self.error_message: str = ""

    def __repr__(self) -> str:
        """String representation of the job."""
        return f"BuildJob({self.job_id}, {self.project_name}, {self.status})"

    def get_info(self) -> dict:
        """
        Get a serializable representation of the queued build job.

        Returns:
            Dictionary with build job details.
        """
        return {
            "job_id": self.job_id,
            "project_name": self.project_name,
            "branch": self.branch,
            "commit_hash": self.commit_hash,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
            "started_at": self.started_at.isoformat()
            if self.started_at
            else None,
            "completed_at": self.completed_at.isoformat()
            if self.completed_at
            else None,
            "agent": self.agent,
            "error_message": self.error_message,
        }


class JobQueue:
    """
    FIFO Queue for managing build jobs.

    This queue ensures jobs are processed in the order they arrive,
    following the First-In, First-Out principle.

    Attributes:
        _items: List containing job items.
    """

    def __init__(self) -> None:
        """Initialize an empty job queue."""
        self._items: List[BuildJob] = []

    def enqueue(self, job: BuildJob) -> None:
        """
        Add a job to the end of the queue.

        Args:
            job: BuildJob to add.
        """
        self._items.append(job)

    def dequeue(self) -> Optional[BuildJob]:
        """
        Remove and return the job at the front of the queue.

        Returns:
            The first job in the queue, or None if queue is empty.
        """
        if not self.is_empty():
            return self._items.pop(0)
        return None

    def peek(self) -> Optional[BuildJob]:
        """
        View the job at the front without removing it.

        Returns:
            The first job in the queue, or None if queue is empty.
        """
        if not self.is_empty():
            return self._items[0]
        return None

    def is_empty(self) -> bool:
        """
        Check if the queue is empty.

        Returns:
            True if queue is empty, False otherwise.
        """
        return len(self._items) == 0

    def size(self) -> int:
        """
        Get the number of jobs in the queue.

        Returns:
            Number of jobs.
        """
        return len(self._items)

    def get_all_jobs(self) -> List[BuildJob]:
        """
        Get all jobs in the queue.

        Returns:
            List of all jobs in queue order.
        """
        return self._items.copy()

    def clear(self) -> None:
        """Clear all jobs from the queue."""
        self._items.clear()

    def remove_job(self, job_id: str) -> bool:
        """
        Remove a specific job by ID.

        Args:
            job_id: ID of the job to remove.

        Returns:
            True if job was removed, False if not found.
        """
        for i, job in enumerate(self._items):
            if job.job_id == job_id:
                self._items.pop(i)
                return True
        return False

    def get_job_position(self, job_id: str) -> Optional[int]:
        """
        Get the position of a job in the queue.

        Args:
            job_id: ID of the job.

        Returns:
            Position in queue (0-indexed), or None if not found.
        """
        for i, job in enumerate(self._items):
            if job.job_id == job_id:
                return i
        return None
