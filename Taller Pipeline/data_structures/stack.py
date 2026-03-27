"""
Stack data structure for Emergency Rollback management.

This module implements a LIFO (Last-In, First-Out) stack to manage
production version history and enable emergency rollbacks.
"""

from typing import Optional, List
from datetime import datetime


class ProductionVersion:
    """
    Represents a production version for rollback purposes.

    Attributes:
        version_id: Unique version identifier.
        version_tag: Version tag (e.g., v1.2.3).
        build_id: Associated build job ID.
        deployed_at: Timestamp of deployment.
        status: Current status of the version.
    """

    def __init__(
        self, version_id: str, version_tag: str, build_id: str, commit_hash: str = ""
    ) -> None:
        """
        Initialize a production version.

        Args:
            version_id: Unique version identifier.
            version_tag: Version tag.
            build_id: Associated build job ID.
            commit_hash: Git commit hash.
        """
        self.version_id: str = version_id
        self.version_tag: str = version_tag
        self.build_id: str = build_id
        self.commit_hash: str = commit_hash
        self.deployed_at: datetime = datetime.now()
        self.status: str = "active"
        self.rollback_notes: str = ""

    def __repr__(self) -> str:
        """String representation of the version."""
        return f"ProductionVersion({self.version_tag}, {self.status})"


class RollbackStack:
    """
    LIFO Stack for managing production versions and emergency rollbacks.

    This stack ensures the most recent version is rolled back first,
    following the Last-In, First-Out principle.

    Attributes:
        _items: Stack containing ProductionVersion items.
    """

    def __init__(self, max_size: int = 50) -> None:
        """
        Initialize an empty rollback stack.

        Args:
            max_size: Maximum number of versions to keep in stack.
        """
        self._items: List[ProductionVersion] = []
        self._max_size: int = max_size
        self._rollback_history: List[tuple[str, str]] = []  # (from, to)

    def push(self, version: ProductionVersion) -> bool:
        """
        Push a new version onto the stack.

        Args:
            version: ProductionVersion to push.

        Returns:
            True if successful, False if stack is full.
        """
        if len(self._items) >= self._max_size:
            # Remove oldest version
            self._items.pop(0)

        version.status = "active"
        self._items.append(version)
        return True

    def pop(self) -> Optional[ProductionVersion]:
        """
        Remove and return the top version from the stack.

        Returns:
            The top version in the stack, or None if stack is empty.
        """
        if not self.is_empty():
            return self._items.pop()
        return None

    def peek(self) -> Optional[ProductionVersion]:
        """
        View the top version without removing it.

        Returns:
            The top version in the stack, or None if stack is empty.
        """
        if not self.is_empty():
            return self._items[-1]
        return None

    def is_empty(self) -> bool:
        """
        Check if the stack is empty.

        Returns:
            True if stack is empty, False otherwise.
        """
        return len(self._items) == 0

    def size(self) -> int:
        """
        Get the number of versions in the stack.

        Returns:
            Number of versions.
        """
        return len(self._items)

    def get_all_versions(self) -> List[ProductionVersion]:
        """
        Get all versions in the stack.

        Returns:
            List of all versions (oldest to newest).
        """
        return self._items.copy()

    def rollback_to_previous(self) -> Optional[ProductionVersion]:
        """
        Execute emergency rollback to previous version.

        Returns:
            The previous version to rollback to, or None if insufficient history.
        """
        if len(self._items) < 2:
            return None

        current = self._items[-1]
        current.status = "rolled_back"

        # Get the previous version
        previous = self._items[-2]
        previous.status = "active"

        # Record rollback
        self._rollback_history.append((current.version_tag, previous.version_tag))

        # Remove current and return previous
        self._items.pop()
        return previous

    def get_rollback_history(self) -> List[tuple[str, str]]:
        """
        Get the history of rollback operations.

        Returns:
            List of (from_version, to_version) tuples.
        """
        return self._rollback_history.copy()

    def get_version_by_tag(self, version_tag: str) -> Optional[ProductionVersion]:
        """
        Find a version by its tag.

        Args:
            version_tag: The version tag to search for.

        Returns:
            ProductionVersion if found, None otherwise.
        """
        for version in self._items:
            if version.version_tag == version_tag:
                return version
        return None

    def clear(self) -> None:
        """Clear all versions from the stack."""
        self._items.clear()
        self._rollback_history.clear()
