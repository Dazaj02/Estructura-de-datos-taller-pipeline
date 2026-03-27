"""
Stage module for CI/CD Pipeline Simulator.

Represents individual pipeline stages and their execution.
"""

from typing import Optional
from datetime import datetime
from enum import Enum
import random


class StageStatus(Enum):
    """Enumeration of stage statuses."""

    PENDING = "pending"
    RUNNING = "running"
    SUCCESS = "success"
    FAILED = "failed"
    SKIPPED = "skipped"


class PipelineStage:
    """
    Represents a stage in the CI/CD pipeline.

    Attributes:
        name: Name of the stage.
        description: Description of what the stage does.
        status: Current status.
        duration: How long the stage takes to execute.
        logs: List of log messages from this stage.
    """

    def __init__(
        self,
        name: str,
        description: str,
        base_duration: float = 10.0,
        failure_rate: float = 0.0,
    ) -> None:
        """
        Initialize a pipeline stage.

        Args:
            name: Stage name (Checkout, Install, Lint, Test, Deploy).
            description: Description of the stage.
            base_duration: Base duration in seconds.
            failure_rate: Probability of failure (0.0-1.0).
        """
        self.name: str = name
        self.description: str = description
        self.status: StageStatus = StageStatus.PENDING
        self.base_duration: float = base_duration
        self.failure_rate: float = failure_rate
        self.start_time: Optional[datetime] = None
        self.end_time: Optional[datetime] = None
        self.actual_duration: float = 0.0
        self.logs: list[str] = []
        self.error_message: str = ""

    def start(self) -> None:
        """Start the stage execution."""
        self.status = StageStatus.RUNNING
        self.start_time = datetime.now()
        self.logs.clear()
        self.logs.append(f"Starting {self.name} stage...")

    def add_log(self, message: str) -> None:
        """
        Add a log message.

        Args:
            message: Log message.
        """
        self.logs.append(message)

    def complete(self, success: bool = True, error_message: str = "") -> None:
        """
        Mark stage as complete.

        Args:
            success: Whether stage completed successfully.
            error_message: Error message if failed.
        """
        self.end_time = datetime.now()

        if self.start_time:
            self.actual_duration = (
                self.end_time - self.start_time
            ).total_seconds()

        if success:
            self.status = StageStatus.SUCCESS
            self.logs.append(f"SUCCESS: {self.name} completed successfully")
        else:
            self.status = StageStatus.FAILED
            self.error_message = error_message
            self.logs.append(f"FAILED: {self.name} failed: {error_message}")

    def simulate_execution(self) -> bool:
        """
        Simulate stage execution with random success/failure.

        Returns:
            True if execution was successful, False otherwise.
        """
        self.start()

        # Simulate work
        success = random.random() > self.failure_rate

        if success:
            self.logs.append(f"Building and testing {self.name}...")
            self.logs.append(f"SUCCESS: {self.name} passed all checks")
            self.complete(success=True)
        else:
            self.logs.append(f"FAILED: Error detected in {self.name}")
            error_msg = f"{self.name} stage failed"
            self.complete(success=False, error_message=error_msg)

        return success

    def reset(self) -> None:
        """Reset the stage to its initial state."""
        self.status = StageStatus.PENDING
        self.start_time = None
        self.end_time = None
        self.actual_duration = 0.0
        self.logs.clear()
        self.error_message = ""

    def get_info(self) -> dict:
        """
        Get stage information.

        Returns:
            Dictionary with stage details.
        """
        return {
            "name": self.name,
            "description": self.description,
            "status": self.status.value,
            "duration": self.actual_duration,
            "expected_duration": self.base_duration,
            "failure_rate": self.failure_rate,
            "start_time": self.start_time.isoformat()
            if self.start_time
            else None,
            "end_time": self.end_time.isoformat() if self.end_time else None,
            "error_message": self.error_message,
            "log_count": len(self.logs),
        }

    def __repr__(self) -> str:
        """String representation of the stage."""
        return f"PipelineStage({self.name}, {self.status.value})"
