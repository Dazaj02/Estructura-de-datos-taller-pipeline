"""
Job module for CI/CD Pipeline Simulator.

Represents build jobs in the pipeline.
"""

from typing import Optional
from datetime import datetime
from enum import Enum


class JobStatus(Enum):
    """Enumeration of job statuses."""

    PENDING = "pending"
    QUEUED = "queued"
    RUNNING = "running"
    PASSED = "passed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class JobResult(Enum):
    """Job execution results."""

    SUCCESS = "success"
    FAILURE = "failure"
    CANCELLED = "cancelled"


class Job:
    """
    Represents a CI/CD build job.

    Attributes:
        job_id: Unique job identifier.
        project_name: Name of the project.
        branch: Git branch being built.
        commit_hash: Git commit hash.
        status: Current job status.
    """

    def __init__(
        self,
        job_id: str,
        project_name: str,
        branch: str = "main",
        commit_hash: str = "abc123",
        created_at: Optional[datetime] = None,
        status: JobStatus = JobStatus.PENDING,
    ) -> None:
        """
        Initialize a job.

        Args:
            job_id: Unique job identifier.
            project_name: Name of the project.
            branch: Git branch.
            commit_hash: Git commit hash.
        """
        self.job_id: str = job_id
        self.project_name: str = project_name
        self.branch: str = branch
        self.commit_hash: str = commit_hash
        self.status: JobStatus = status
        self.created_at: datetime = created_at or datetime.now()
        self.started_at: Optional[datetime] = None
        self.completed_at: Optional[datetime] = None
        self.assigned_agent: Optional[str] = None
        self.result: Optional[JobResult] = None
        self.error_message: str = ""
        self.stages_completed: dict[str, bool] = {
            "Checkout": False,
            "Install": False,
            "Lint": False,
            "Test": False,
            "Deploy": False,
        }
        self.duration: float = 0.0

    def start_execution(self, agent_id: str) -> None:
        """
        Mark job as started.

        Args:
            agent_id: ID of the agent executing this job.
        """
        self.status = JobStatus.RUNNING
        self.started_at = datetime.now()
        self.assigned_agent = agent_id

    def mark_stage_complete(self, stage_name: str, success: bool = True) -> None:
        """
        Mark a pipeline stage as complete.

        Args:
            stage_name: Name of the stage.
            success: Whether the stage completed successfully.
        """
        if stage_name in self.stages_completed:
            self.stages_completed[stage_name] = success

        if not success:
            self.status = JobStatus.FAILED
            self.result = JobResult.FAILURE

    def complete(self, success: bool = True) -> None:
        """
        Mark job as complete.

        Args:
            success: Whether the job completed successfully.
        """
        self.completed_at = datetime.now()

        if self.started_at:
            self.duration = (
                self.completed_at - self.started_at
            ).total_seconds()

        if success:
            self.status = JobStatus.PASSED
            self.result = JobResult.SUCCESS
        else:
            self.status = JobStatus.FAILED
            self.result = JobResult.FAILURE

    def cancel(self, reason: str = "") -> None:
        """
        Cancel the job.

        Args:
            reason: Reason for cancellation.
        """
        self.status = JobStatus.CANCELLED
        self.result = JobResult.CANCELLED
        self.error_message = reason
        self.completed_at = datetime.now()

    def set_error(self, error_message: str) -> None:
        """
        Set an error for this job.

        Args:
            error_message: Description of the error.
        """
        self.error_message = error_message
        self.status = JobStatus.FAILED
        self.result = JobResult.FAILURE

    def get_progress(self) -> float:
        """
        Get the job progress percentage.

        Returns:
            Progress percentage (0-100).
        """
        if self.status == JobStatus.PENDING or self.status == JobStatus.QUEUED:
            return 0.0

        completed_stages = sum(
            1 for completed in self.stages_completed.values() if completed
        )
        total_stages = len(self.stages_completed)

        return (completed_stages / total_stages) * 100

    def get_info(self) -> dict:
        """
        Get job information.

        Returns:
            Dictionary with job details.
        """
        return {
            "job_id": self.job_id,
            "project_name": self.project_name,
            "branch": self.branch,
            "commit_hash": self.commit_hash,
            "status": self.status.value,
            "assigned_agent": self.assigned_agent,
            "created_at": self.created_at.isoformat(),
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "completed_at": self.completed_at.isoformat()
            if self.completed_at
            else None,
            "duration": self.duration,
            "progress": self.get_progress(),
            "stages_completed": self.stages_completed,
            "result": self.result.value if self.result else None,
            "error_message": self.error_message,
        }

    def __repr__(self) -> str:
        """String representation of the job."""
        return f"Job({self.job_id}, {self.project_name}, {self.status.value})"
