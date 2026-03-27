# API Reference - CI/CD Pipeline Simulator

## Table of Contents
1. [Data Structures](#data-structures)
2. [Pipeline Components](#pipeline-components)
3. [Simulator API](#simulator-api)
4. [UI Components](#ui-components)

---

## Data Structures

### ExecutionAgentArray

Located in: `data_structures/array.py`

#### Overview
Fixed-size array managing execution agents (Ubuntu, Windows, macOS, Alpine).

#### Methods

##### `get_agents() -> List[str]`
Get all available agents.

**Returns**: List of agent names
```python
agents = agent_array.get_agents()
# Result: ['Ubuntu', 'Windows', 'macOS', 'Alpine']
```

##### `get_agent_at(index: int) -> Optional[str]`
Get agent at specific index.

**Parameters**:
- `index` (int): 0-3

**Returns**: Agent name or None

```python
agent = agent_array.get_agent_at(0)
# Result: 'Ubuntu'
```

##### `get_agent_status(agent_name: str) -> Optional[dict]`
Get agent status information.

**Parameters**:
- `agent_name` (str): Name of the agent

**Returns**: Dictionary with status data
```python
status = agent_array.get_agent_status("Ubuntu")
# Result: {
#     "status": "busy",
#     "load": 75,
#     "jobs_completed": 5
# }
```

##### `set_agent_status(agent_name: str, status: str, load: int = 0) -> bool`
Update agent status.

**Parameters**:
- `agent_name` (str): Agent name
- `status` (str): "idle", "busy", "error", "offline"
- `load` (int): CPU load 0-100

**Returns**: True if successful

```python
success = agent_array.set_agent_status("Ubuntu", "busy", 75)
```

##### `get_all_status() -> dict`
Get status of all agents.

**Returns**: Dictionary with all agents' status

---

### JobQueue

Located in: `data_structures/queue.py`

#### Overview
FIFO queue for managing build jobs.

#### BuildJob Class

##### Constructor
```python
BuildJob(
    job_id: str,
    project_name: str,
    branch: str = "main",
    commit_hash: str = ""
)
```

**Properties**:
- `job_id`: Unique identifier
- `project_name`: Name of project
- `branch`: Git branch
- `commit_hash`: Git commit hash
- `status`: Job status
- `created_at`: Creation timestamp
- `agent`: Assigned agent

#### JobQueue Methods

##### `enqueue(job: BuildJob) -> None`
Add job to queue.

```python
job = BuildJob("job-001", "my-app")
queue.enqueue(job)
```

##### `dequeue() -> Optional[BuildJob]`
Remove and return first job.

```python
job = queue.dequeue()
if job:
    print(f"Processing: {job.project_name}")
```

##### `peek() -> Optional[BuildJob]`
View first job without removing.

```python
next_job = queue.peek()
if next_job:
    print(f"Next up: {next_job.project_name}")
```

##### `size() -> int`
Get number of jobs in queue.

```python
count = queue.size()
print(f"Queue size: {count}")
```

##### `get_all_jobs() -> List[BuildJob]`
Get all jobs in queue.

```python
all_jobs = queue.get_all_jobs()
```

##### `get_job_position(job_id: str) -> Optional[int]`
Get position of job in queue (0-indexed).

```python
position = queue.get_job_position("job-001")
if position is not None:
    print(f"Job at position: {position}")
```

---

### RollbackStack

Located in: `data_structures/stack.py`

#### Overview
LIFO stack for emergency rollback management.

#### ProductionVersion Class

##### Constructor
```python
ProductionVersion(
    version_id: str,
    version_tag: str,
    build_id: str,
    commit_hash: str = ""
)
```

#### RollbackStack Methods

##### `push(version: ProductionVersion) -> bool`
Push version onto stack.

```python
version = ProductionVersion("v1", "v1.0.0", "job-123")
success = rollback_stack.push(version)
```

##### `pop() -> Optional[ProductionVersion]`
Remove and return top version.

```python
version = rollback_stack.pop()
```

##### `peek() -> Optional[ProductionVersion]`
View top version without removing.

```python
current = rollback_stack.peek()
if current:
    print(f"Current version: {current.version_tag}")
```

##### `rollback_to_previous() -> Optional[ProductionVersion]`
Execute emergency rollback.

```python
previous = rollback_stack.rollback_to_previous()
if previous:
    print(f"Rolled back to: {previous.version_tag}")
```

##### `get_rollback_history() -> List[Tuple[str, str]]`
Get rollback history.

```python
history = rollback_stack.get_rollback_history()
for from_ver, to_ver in history:
    print(f"{from_ver} → {to_ver}")
```

---

### PipelineLinkedList

Located in: `data_structures/linked_list.py`

#### Overview
Singly linked list representing pipeline stages.

#### Node Class

**Properties**:
- `stage_type`: StageType enum
- `status`: Stage status
- `duration`: Execution duration
- `next`: Pointer to next node
- `logs`: List of log messages

#### PipelineLinkedList Methods

##### `get_all_stages() -> List[Node]`
Get all pipeline stages in order.

```python
stages = pipeline.get_all_stages()
for stage in stages:
    print(f"{stage.stage_type.value}: {stage.status}")
```

##### `get_stage_by_type(stage_type: StageType) -> Optional[Node]`
Find stage by type.

```python
checkout_stage = pipeline.get_stage_by_type(StageType.CHECKOUT)
```

##### `update_stage_status(stage_type: StageType, status: str) -> bool`
Update stage status.

```python
success = pipeline.update_stage_status(
    StageType.TEST,
    "success"
)
```

##### `get_next_stage(current_stage: StageType) -> Optional[Node]`
Get next stage.

```python
next_stage = pipeline.get_next_stage(StageType.INSTALL)
```

##### `get_stage_index(stage_type: StageType) -> Optional[int]`
Get stage position index.

```python
index = pipeline.get_stage_index(StageType.DEPLOY)
# Result: 4
```

---

### LogViewer

Located in: `data_structures/log_viewer.py`

#### Overview
Real-time log viewer with search and filtering.

#### LogEntry Class

**Properties**:
- `timestamp`: When log was created
- `level`: LogLevel enum
- `source`: Log source
- `message`: Log message
- `job_id`: Associated job ID

#### LogLevel Enum
```python
LogLevel.INFO
LogLevel.WARNING
LogLevel.ERROR
LogLevel.DEBUG
LogLevel.SUCCESS
```

#### LogViewer Methods

##### `add_log(message: str, level: LogLevel = LogLevel.INFO, source: str = "Pipeline", job_id: str = "") -> None`
Add log entry.

```python
log_viewer.add_log(
    "Build started",
    LogLevel.INFO,
    "Checkout",
    "job-001"
)
```

##### `get_all_logs() -> List[LogEntry]`
Get all logs.

```python
logs = log_viewer.get_all_logs()
```

##### `search_logs(query: str) -> List[LogEntry]`
Search logs by message.

```python
results = log_viewer.search_logs("error")
```

##### `filter_by_level(level: LogLevel) -> List[LogEntry]`
Filter by log level.

```python
errors = log_viewer.filter_by_level(LogLevel.ERROR)
```

##### `filter_by_source(source: str) -> List[LogEntry]`
Filter by source.

```python
stage_logs = log_viewer.filter_by_source("Stage:Test")
```

##### `filter_by_job(job_id: str) -> List[LogEntry]`
Filter by job ID.

```python
job_logs = log_viewer.filter_by_job("job-001")
```

##### `filter_multiple(level: Optional[LogLevel] = None, source: Optional[str] = None, job_id: Optional[str] = None) -> List[LogEntry]`
Filter by multiple criteria.

```python
results = log_viewer.filter_multiple(
    level=LogLevel.ERROR,
    source="Stage:Test",
    job_id="job-001"
)
```

##### `get_recent_logs(count: int = 100) -> List[LogEntry]`
Get most recent logs.

```python
recent = log_viewer.get_recent_logs(10)
```

##### `export_logs_as_text() -> str`
Export as formatted text.

```python
text = log_viewer.export_logs_as_text()
```

##### `export_logs_as_json() -> List[dict]`
Export as JSON.

```python
json_data = log_viewer.export_logs_as_json()
```

---

## Pipeline Components

### Agent

Located in: `pipeline/agent.py`

#### Constructor
```python
Agent(agent_id: str, agent_type: str)
```

#### Methods

##### `assign_job(job_id: str) -> bool`
Assign job to agent.

##### `complete_job(success: bool = True) -> Optional[str]`
Mark job as complete.

##### `set_error(error_message: str) -> None`
Set agent to error state.

##### `is_available() -> bool`
Check if agent is available.

##### `get_info() -> dict`
Get agent information.

---

### Job

Located in: `pipeline/job.py`

#### Constructor
```python
Job(job_id: str, project_name: str, branch: str = "main", commit_hash: str = "")
```

#### JobStatus Enum
```python
JobStatus.PENDING
JobStatus.QUEUED
JobStatus.RUNNING
JobStatus.PASSED
JobStatus.FAILED
JobStatus.CANCELLED
```

#### Methods

##### `start_execution(agent_id: str) -> None`
Mark job as started.

##### `mark_stage_complete(stage_name: str, success: bool = True) -> None`
Mark stage as complete.

##### `complete(success: bool = True) -> None`
Mark job as complete.

##### `get_progress() -> float`
Get job progress (0-100).

##### `get_info() -> dict`
Get job information.

---

### PipelineStage

Located in: `pipeline/stage.py`

#### Constructor
```python
PipelineStage(
    name: str,
    description: str,
    base_duration: float = 10.0,
    failure_rate: float = 0.0
)
```

#### StageStatus Enum
```python
StageStatus.PENDING
StageStatus.RUNNING
StageStatus.SUCCESS
StageStatus.FAILED
StageStatus.SKIPPED
```

#### Methods

##### `start() -> None`
Start stage execution.

##### `add_log(message: str) -> None`
Add log message.

##### `complete(success: bool = True, error_message: str = "") -> None`
Mark stage as complete.

##### `simulate_execution() -> bool`
Simulate stage execution.

##### `get_info() -> dict`
Get stage information.

---

## Simulator API

### PipelineSimulator

Located in: `pipeline/simulator.py`

#### Methods

##### `submit_job(project_name: str, branch: str = "main", commit_hash: str = "") -> str`
Submit a new build job.

**Returns**: Job ID

```python
job_id = simulator.submit_job("my-app", "develop", "abc123")
```

##### `assign_jobs_to_agents() -> None`
Assign pending jobs to available agents.

```python
simulator.assign_jobs_to_agents()
```

##### `emergency_rollback() -> Optional[str]`
Execute emergency rollback.

**Returns**: Version tag rolled back to, or None

```python
version = simulator.emergency_rollback()
if version:
    print(f"Rolled back to {version}")
```

##### `get_agent_status() -> dict`
Get status of all agents.

**Returns**: Dictionary with agent statuses

```python
status = simulator.get_agent_status()
for agent_id, info in status.items():
    print(f"{agent_id}: {info['status']}")
```

##### `get_pipeline_stages() -> List[dict]`
Get all pipeline stages.

```python
stages = simulator.get_pipeline_stages()
```

##### `get_completed_jobs() -> List[dict]`
Get all completed jobs.

```python
completed = simulator.get_completed_jobs()
```

##### `get_failed_jobs() -> List[dict]`
Get all failed jobs.

```python
failed = simulator.get_failed_jobs()
```

##### `get_current_version() -> Optional[dict]`
Get current production version.

```python
version = simulator.get_current_version()
```

##### `get_rollback_history() -> List[Tuple[str, str]]`
Get rollback history.

```python
history = simulator.get_rollback_history()
```

##### `get_statistics() -> dict`
Get simulator statistics.

**Returns**: Dictionary with statistics

```python
stats = simulator.get_statistics()
print(f"Total jobs: {stats['total_jobs']}")
print(f"Success rate: {stats['success_rate']}%")
```

##### `reset_simulator() -> None`
Reset simulator to initial state.

```python
simulator.reset_simulator()
```

##### `get_recent_logs(count: int = 100) -> List[str]`
Get recent log entries.

```python
logs = simulator.get_recent_logs(50)
```

---

## UI Components

### Dashboard module

Located in: `ui/dashboard.py`

#### Functions

##### `render_agent_dashboard(simulator: PipelineSimulator) -> None`
Render agent status dashboard.

##### `render_job_queue(simulator: PipelineSimulator) -> None`
Render current job queue.

##### `render_job_statistics(simulator: PipelineSimulator) -> None`
Render job statistics.

##### `render_production_versions(simulator: PipelineSimulator) -> None`
Render production versions and rollback info.

### Pipeline Visualization module

Located in: `ui/pipeline_viz.py`

#### Functions

##### `render_pipeline_stages(simulator: PipelineSimulator) -> None`
Render pipeline stages flow visualization.

##### `render_pipeline_details(simulator: PipelineSimulator) -> None`
Render detailed pipeline information.

##### `render_stage_comparison(stages_data: List[dict]) -> None`
Render stage performance comparison.

### Log Console module

Located in: `ui/log_console.py`

#### Functions

##### `render_log_console(simulator: PipelineSimulator) -> None`
Render complete log console with filtering.

##### `render_log_export(simulator: PipelineSimulator) -> None`
Render log export options.

---

## Usage Examples

### Complete Workflow

```python
from pipeline.simulator import PipelineSimulator

# Initialize simulator
simulator = PipelineSimulator()

# Submit jobs
job_id_1 = simulator.submit_job("web-app", "main", "abc123")
job_id_2 = simulator.submit_job("backend", "develop", "def456")

# Process jobs
simulator.assign_jobs_to_agents()

# Get status
stats = simulator.get_statistics()
print(f"Completed: {stats['completed_jobs']}")
print(f"Failed: {stats['failed_jobs']}")

# Get logs
logs = simulator.get_recent_logs(50)
for log in logs:
    print(log)

# Emergency rollback if needed
version = simulator.emergency_rollback()

# Get full details
version_info = simulator.get_current_version()
rollback_history = simulator.get_rollback_history()
```

### Working with Data Structures Directly

```python
from data_structures.array import ExecutionAgentArray
from data_structures.queue import JobQueue, BuildJob
from data_structures.stack import RollbackStack, ProductionVersion
from data_structures.linked_list import PipelineLinkedList

# Array
agents = ExecutionAgentArray()
agents.set_agent_status("Ubuntu", "busy", 80)

# Queue
queue = JobQueue()
job = BuildJob("job-1", "project-a")
queue.enqueue(job)
next_job = queue.dequeue()

# Stack
versions = RollbackStack()
version = ProductionVersion("v1", "v1.0.0", "build-1")
versions.push(version)

# Linked List
pipeline = PipelineLinkedList()
checkout = pipeline.get_stage_by_type(StageType.CHECKOUT)
install = pipeline.get_next_stage(StageType.CHECKOUT)
```
