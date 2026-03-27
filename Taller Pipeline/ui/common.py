"""
Common UI helper functions for the Streamlit interface.
"""

from __future__ import annotations

from datetime import datetime
from typing import Optional


STATUS_COLORS: dict[str, str] = {
    "idle": "#3fa46a",
    "busy": "#d78a1d",
    "error": "#cb4f4f",
    "offline": "#6c757d",
    "pending": "#7a7f87",
    "queued": "#3f6ec6",
    "running": "#d78a1d",
    "success": "#3fa46a",
    "passed": "#3fa46a",
    "failed": "#cb4f4f",
    "cancelled": "#6c757d",
    "active": "#3fa46a",
    "available": "#3f6ec6",
    "rolled_back": "#cb4f4f",
    "skipped": "#6c757d",
}


def format_timestamp(timestamp: Optional[str], empty_label: str = "Not available") -> str:
    """
    Format an ISO timestamp for display.

    Args:
        timestamp: ISO formatted timestamp or None.
        empty_label: Text shown when no timestamp exists.

    Returns:
        Human readable date-time string.
    """
    if not timestamp:
        return empty_label

    try:
        return datetime.fromisoformat(timestamp).strftime("%Y-%m-%d %H:%M:%S")
    except ValueError:
        return timestamp


def format_status(status: str) -> str:
    """
    Convert a raw status string into title case for display.

    Args:
        status: Raw status value.

    Returns:
        Readable status label.
    """
    return status.replace("_", " ").title()


def get_status_color(status: str) -> str:
    """
    Resolve a consistent color for a status label.

    Args:
        status: Raw status value.

    Returns:
        Hex color code.
    """
    return STATUS_COLORS.get(status.lower(), "#516076")


def build_status_badge(status: str) -> str:
    """
    Build a small HTML status badge.

    Args:
        status: Raw status value.

    Returns:
        HTML string for use with ``st.markdown(..., unsafe_allow_html=True)``.
    """
    color = get_status_color(status)
    label = format_status(status)
    return (
        "<span style=\""
        f"display:inline-block;padding:0.2rem 0.65rem;border-radius:999px;"
        f"background:{color}18;color:{color};font-weight:600;font-size:0.85rem;"
        f"border:1px solid {color}44;\">{label}</span>"
    )
