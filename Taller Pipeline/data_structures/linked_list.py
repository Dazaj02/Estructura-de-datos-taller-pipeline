"""
Singly Linked List data structure for Pipeline Stages.

This module implements a singly linked list to represent pipeline stages
in a sequential order (Checkout -> Install -> Lint -> Test -> Deploy).
"""

from typing import Optional, List
from enum import Enum


class StageType(Enum):
    """Enumeration of pipeline stages."""

    CHECKOUT = "Checkout"
    INSTALL = "Install"
    LINT = "Lint"
    TEST = "Test"
    DEPLOY = "Deploy"


class Node:
    """
    Node in the pipeline stage linked list.

    Attributes:
        stage_type: The type of stage this node represents.
        status: Current status of the stage.
        duration: Duration of stage execution in seconds.
        next: Reference to the next node in the list.
    """

    def __init__(self, stage_type: StageType) -> None:
        """
        Initialize a pipeline stage node.

        Args:
            stage_type: Type of stage this node represents.
        """
        self.stage_type: StageType = stage_type
        self.status: str = "pending"  # pending, running, success, failed
        self.duration: float = 0.0
        self.next: Optional[Node] = None
        self.logs: List[str] = []
        self.start_time: Optional[float] = None
        self.end_time: Optional[float] = None

    def __repr__(self) -> str:
        """String representation of the node."""
        return f"Node({self.stage_type.value}, {self.status})"

    def add_log(self, log_message: str) -> None:
        """
        Add a log message to this stage.

        Args:
            log_message: Message to log.
        """
        self.logs.append(log_message)


class PipelineLinkedList:
    """
    Singly Linked List representing the CI/CD pipeline stages.

    This structure maintains the order of pipeline stages and allows
    traversal from checkout through deployment.

    Attributes:
        _head: Reference to the first node in the pipeline.
    """

    def __init__(self) -> None:
        """Initialize the pipeline with standard stages."""
        self._head: Optional[Node] = None
        self._build_standard_pipeline()

    def _build_standard_pipeline(self) -> None:
        """Build the standard pipeline stages."""
        stages = [
            StageType.CHECKOUT,
            StageType.INSTALL,
            StageType.LINT,
            StageType.TEST,
            StageType.DEPLOY,
        ]

        for i, stage in enumerate(stages):
            node = Node(stage)
            if i == 0:
                self._head = node
            else:
                self._append_node(node)

    def _append_node(self, node: Node) -> None:
        """
        Append a node to the end of the linked list.

        Args:
            node: Node to append.
        """
        if self._head is None:
            self._head = node
            return

        current = self._head
        while current.next is not None:
            current = current.next
        current.next = node

    def get_head(self) -> Optional[Node]:
        """
        Get the first stage node.

        Returns:
            The first node in the pipeline.
        """
        return self._head

    def get_all_stages(self) -> List[Node]:
        """
        Get all stages in order.

        Returns:
            List of all nodes in order.
        """
        stages: List[Node] = []
        current = self._head

        while current is not None:
            stages.append(current)
            current = current.next

        return stages

    def get_stage_by_type(self, stage_type: StageType) -> Optional[Node]:
        """
        Find a stage by its type.

        Args:
            stage_type: Type of stage to find.

        Returns:
            The stage node if found, None otherwise.
        """
        current = self._head

        while current is not None:
            if current.stage_type == stage_type:
                return current
            current = current.next

        return None

    def update_stage_status(self, stage_type: StageType, status: str) -> bool:
        """
        Update the status of a specific stage.

        Args:
            stage_type: Type of stage to update.
            status: New status (pending, running, success, failed).

        Returns:
            True if updated, False if stage not found.
        """
        node = self.get_stage_by_type(stage_type)
        if node is None:
            return False

        node.status = status
        return True

    def get_next_stage(self, current_stage: StageType) -> Optional[Node]:
        """
        Get the next stage after a given stage.

        Args:
            current_stage: Current stage type.

        Returns:
            The next stage node, or None if current is the last stage.
        """
        current = self.get_stage_by_type(current_stage)
        if current is not None:
            return current.next
        return None

    def get_stage_index(self, stage_type: StageType) -> Optional[int]:
        """
        Get the index position of a stage.

        Args:
            stage_type: Type of stage.

        Returns:
            Index of the stage (0-based), or None if not found.
        """
        current = self._head
        index = 0

        while current is not None:
            if current.stage_type == stage_type:
                return index
            index += 1
            current = current.next

        return None

    def reset_pipeline(self) -> None:
        """Reset all stages to pending status."""
        current = self._head

        while current is not None:
            current.status = "pending"
            current.duration = 0.0
            current.logs.clear()
            current.start_time = None
            current.end_time = None
            current = current.next

    def get_total_stages(self) -> int:
        """
        Get the total number of stages.

        Returns:
            Total number of stages in the pipeline.
        """
        count = 0
        current = self._head

        while current is not None:
            count += 1
            current = current.next

        return count
