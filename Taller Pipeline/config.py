"""
Configuration constants for the CI/CD Pipeline Simulator.

This module contains all configurable parameters for the pipeline simulator.
"""

# ============================================================================
# EXECUTION AGENTS CONFIGURATION
# ============================================================================

# Agent types (array-based, fixed size)
AGENT_TYPES = [
    "Ubuntu",
    "Windows",
    "macOS",
    "Alpine",
]

# Maximum number of agents
MAX_AGENTS = len(AGENT_TYPES)

# ============================================================================
# JOB QUEUE CONFIGURATION
# ============================================================================

# Maximum jobs in queue
MAX_QUEUE_SIZE = 1000

# Job processing batch size (jobs to process per update)
JOB_BATCH_SIZE = 4

# ============================================================================
# ROLLBACK STACK CONFIGURATION
# ============================================================================

# Maximum production versions to keep in stack
MAX_ROLLBACK_HISTORY = 50

# ============================================================================
# PIPELINE STAGES CONFIGURATION
# ============================================================================

# Pipeline stages (linked list structure)
PIPELINE_STAGES = [
    {
        "name": "Checkout",
        "description": "Clone repository and prepare workspace",
        "base_duration": 5.0,
        "failure_rate": 0.0,
    },
    {
        "name": "Install",
        "description": "Install dependencies and setup environment",
        "base_duration": 10.0,
        "failure_rate": 0.05,
    },
    {
        "name": "Lint",
        "description": "Analyze code quality and style",
        "base_duration": 8.0,
        "failure_rate": 0.1,
    },
    {
        "name": "Test",
        "description": "Execute unit and integration tests",
        "base_duration": 15.0,
        "failure_rate": 0.15,
    },
    {
        "name": "Deploy",
        "description": "Deploy to production environment",
        "base_duration": 12.0,
        "failure_rate": 0.05,
    },
]

# ============================================================================
# LOG VIEWER CONFIGURATION
# ============================================================================

# Maximum number of log entries to keep
MAX_LOG_ENTRIES = 10000

# Log levels
LOG_LEVELS = ["INFO", "WARNING", "ERROR", "DEBUG", "SUCCESS"]

# ============================================================================
# STREAMLIT UI CONFIGURATION
# ============================================================================

# Default tab refresh interval (seconds)
REFRESH_INTERVAL = 2

# Number of recent items to display
RECENT_ITEMS_COUNT = 5

# ============================================================================
# SIMULATION PARAMETERS
# ============================================================================

# Enable/disable random job submission simulation
ENABLE_AUTO_SIMULATION = False

# Auto-simulation interval (seconds)
AUTO_SIMULATION_INTERVAL = 5

# Number of jobs to auto-generate
AUTO_SIMULATION_JOB_COUNT = 3

# ============================================================================
# PERFORMANCE TUNING
# ============================================================================

# Threading enabled for background jobs
ENABLE_THREADING = False

# Database persistence (future feature)
ENABLE_DATABASE = False

# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================

# Log file path (optional)
LOG_FILE_PATH = "pipeline_simulator.log"

# Enable file logging
ENABLE_FILE_LOGGING = False

# ============================================================================
# ADVANCED OPTIONS
# ============================================================================

# Enable debug mode
DEBUG_MODE = False

# Enable performance profiling
ENABLE_PROFILING = False

# Verbose output
VERBOSE_OUTPUT = False
