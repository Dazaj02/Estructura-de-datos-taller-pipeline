"""
Log Viewer using native Python lists for real-time log management.

This module implements a log viewer with filtering and search capabilities
using native Python lists as the underlying data structure.
"""

from typing import List, Optional
from datetime import datetime
from enum import Enum


class LogLevel(Enum):
    """Enumeration of log levels."""

    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    DEBUG = "DEBUG"
    SUCCESS = "SUCCESS"


class LogEntry:
    """
    Represents a single log entry.

    Attributes:
        timestamp: When the log was created.
        level: Log level (INFO, WARNING, ERROR, etc.).
        source: Source of the log (stage name, component, etc.).
        message: The log message.
        job_id: Associated job ID.
    """

    def __init__(
        self,
        message: str,
        level: LogLevel = LogLevel.INFO,
        source: str = "Pipeline",
        job_id: str = "",
    ) -> None:
        """
        Initialize a log entry.

        Args:
            message: The log message.
            level: Log level.
            source: Source of the log.
            job_id: Associated job ID.
        """
        self.timestamp: datetime = datetime.now()
        self.level: LogLevel = level
        self.source: str = source
        self.message: str = message
        self.job_id: str = job_id

    def __repr__(self) -> str:
        """String representation of the log entry."""
        time_str = self.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        return f"[{time_str}] [{self.level.value}] [{self.source}] {self.message}"

    def to_dict(self) -> dict:
        """
        Convert log entry to dictionary.

        Returns:
            Dictionary representation of the log entry.
        """
        return {
            "timestamp": self.timestamp.isoformat(),
            "level": self.level.value,
            "source": self.source,
            "message": self.message,
            "job_id": self.job_id,
        }


class LogViewer:
    """
    Real-time log viewer with filtering and search capabilities.

    Uses native Python lists to store and manage log entries,
    providing efficient searching, filtering, and viewing.

    Attributes:
        _logs: List of all log entries.
        _max_logs: Maximum number of logs to keep.
    """

    def __init__(self, max_logs: int = 10000) -> None:
        """
        Initialize the log viewer.

        Args:
            max_logs: Maximum number of logs to store.
        """
        self._logs: List[LogEntry] = []
        self._max_logs: int = max_logs

    def add_log(
        self,
        message: str,
        level: LogLevel = LogLevel.INFO,
        source: str = "Pipeline",
        job_id: str = "",
    ) -> None:
        """
        Add a new log entry.

        Args:
            message: The log message.
            level: Log level.
            source: Source of the log.
            job_id: Associated job ID.
        """
        entry = LogEntry(message, level, source, job_id)
        self._logs.append(entry)

        # Maintain max size
        if len(self._logs) > self._max_logs:
            self._logs.pop(0)

    def get_all_logs(self) -> List[LogEntry]:
        """
        Get all log entries.

        Returns:
            List of all log entries.
        """
        return self._logs.copy()

    def search_logs(self, query: str) -> List[LogEntry]:
        """
        Search logs by message content.

        Args:
            query: Search query string (case-insensitive).

        Returns:
            List of matching log entries.
        """
        query_lower = query.lower()
        return [log for log in self._logs if query_lower in log.message.lower()]

    def filter_by_level(self, level: LogLevel) -> List[LogEntry]:
        """
        Filter logs by level.

        Args:
            level: The log level to filter by.

        Returns:
            List of logs matching the level.
        """
        return [log for log in self._logs if log.level == level]

    def filter_by_source(self, source: str) -> List[LogEntry]:
        """
        Filter logs by source.

        Args:
            source: The source to filter by.

        Returns:
            List of logs from the specified source.
        """
        return [log for log in self._logs if log.source == source]

    def filter_by_job(self, job_id: str) -> List[LogEntry]:
        """
        Filter logs by job ID.

        Args:
            job_id: The job ID to filter by.

        Returns:
            List of logs for the specified job.
        """
        return [log for log in self._logs if log.job_id == job_id]

    def filter_multiple(
        self,
        level: Optional[LogLevel] = None,
        source: Optional[str] = None,
        job_id: Optional[str] = None,
    ) -> List[LogEntry]:
        """
        Filter logs by multiple criteria.

        Args:
            level: Optional log level filter.
            source: Optional source filter.
            job_id: Optional job ID filter.

        Returns:
            List of logs matching all specified criteria.
        """
        result = self._logs.copy()

        if level is not None:
            result = [log for log in result if log.level == level]

        if source is not None:
            result = [log for log in result if log.source == source]

        if job_id is not None:
            result = [log for log in result if log.job_id == job_id]

        return result

    def get_recent_logs(self, count: int = 100) -> List[LogEntry]:
        """
        Get the most recent log entries.

        Args:
            count: Number of recent logs to retrieve.

        Returns:
            List of the most recent log entries.
        """
        return self._logs[-count:] if len(self._logs) > 0 else []

    def get_logs_count(self) -> int:
        """
        Get the total number of logs.

        Returns:
            Total number of log entries.
        """
        return len(self._logs)

    def clear_logs(self) -> None:
        """Clear all logs."""
        self._logs.clear()

    def get_logs_by_date_range(
        self, start_date: datetime, end_date: datetime
    ) -> List[LogEntry]:
        """
        Get logs within a date range.

        Args:
            start_date: Start of date range.
            end_date: End of date range.

        Returns:
            List of logs within the date range.
        """
        return [
            log
            for log in self._logs
            if start_date <= log.timestamp <= end_date
        ]

    def export_logs_as_text(self) -> str:
        """
        Export all logs as formatted text.

        Returns:
            Formatted text representation of all logs.
        """
        return "\n".join(str(log) for log in self._logs)

    def export_logs_as_json(self) -> List[dict]:
        """
        Export all logs as JSON-serializable dictionaries.

        Returns:
            List of dictionaries representing logs.
        """
        return [log.to_dict() for log in self._logs]

    def get_statistics(self) -> dict:
        """
        Get log statistics.

        Returns:
            Dictionary with log statistics.
        """
        level_count = {}
        source_count = {}

        for log in self._logs:
            level_count[log.level.value] = level_count.get(log.level.value, 0) + 1
            source_count[log.source] = source_count.get(log.source, 0) + 1

        return {
            "total_logs": len(self._logs),
            "by_level": level_count,
            "by_source": source_count,
        }
