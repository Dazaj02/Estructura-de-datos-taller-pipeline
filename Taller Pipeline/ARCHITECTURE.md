# CI/CD Pipeline Simulator - Architecture Documentation

## Overview

This document describes the complete architecture of the CI/CD Pipeline Simulator, including design patterns, data structures, and component relationships.

## System Architecture

### High-Level Components

```
┌─────────────────────────────────────────────────────────────┐
│                  Streamlit UI Layer                        │
│  ┌──────────────┬──────────────┬──────────────────────────┐ │
│  │  Dashboard   │   Pipeline   │    Logs & Export        │ │
│  └──────────────┴──────────────┴──────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────┐
│              Pipeline Simulator (Orchestration)             │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │  PipelineSimulator: Main orchestration engine          │ │
│  │  - Manages job flow and agent allocation              │ │
│  │  - Coordinates pipeline execution                     │ │
│  │  - Handles emergency rollbacks                        │ │
│  └─────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────┐
│               Data Structures Layer                         │
│  ┌────────────┬────────────┬────────────┬──────────────────┐ │
│  │   Array    │   Queue    │   Stack    │  Linked List     │ │
│  │  (Agents)  │  (Jobs)    │ (Versions) │    (Stages)      │ │
│  └────────────┴────────────┴────────────┴──────────────────┘ │
│  ┌────────────────────────────────────────────────────────┐   │
│  │              Log Viewer (Native Lists)                │   │
│  └────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Data Structures

### 1. Array: ExecutionAgentArray
**Purpose**: Manage fixed set of execution agents
**Location**: `data_structures/array.py`
**Key Operations**:
- `get_agents()`: Get all agent names - O(1)
- `get_agent_at(index)`: Access agent by index - O(1)
- `set_agent_status()`: Update agent status - O(1)

**Implementation Details**:
```python
agents = ["Ubuntu", "Windows", "macOS", "Alpine"]  # Fixed array
agent_status = {
    "Ubuntu": {"status": "idle", "load": 0, ...},
    ...
}
```

### 2. Queue: JobQueue (FIFO)
**Purpose**: Manage build jobs in first-in-first-out order
**Location**: `data_structures/queue.py`
**Key Operations**:
- `enqueue(job)`: Add job to queue - O(1)
- `dequeue()`: Remove first job - O(1)
- `peek()`: View first job - O(1)
- `get_job_position(job_id)`: Find job position - O(n)

**Implementation Details**:
```python
_items = []  # Internal list
# Jobs added at end, removed from front
```

### 3. Stack: RollbackStack (LIFO)
**Purpose**: Manage production versions for emergency rollback
**Location**: `data_structures/stack.py`
**Key Operations**:
- `push(version)`: Add version to stack - O(1)
- `pop()`: Remove top version - O(1)
- `peek()`: View top version - O(1)
- `rollback_to_previous()`: Rollback to previous version - O(1)

**Implementation Details**:
```python
_items = []  # Stack stored as list
# Versions added/removed from end (top)
_max_size = 50  # Stack size limit
```

### 4. Singly Linked List: PipelineLinkedList
**Purpose**: Connect pipeline stages sequentially
**Location**: `data_structures/linked_list.py`
**Key Components**:
- **Node**: Represents a stage in the pipeline
- **Node.next**: Pointer to next stage
- **Head**: First node (Checkout stage)

**Key Operations**:
- `get_all_stages()`: Traverse entire pipeline - O(n)
- `get_next_stage(current)`: Move to next stage - O(n)
- `get_stage_by_type()`: Find specific stage - O(n)

**Structure**:
```
Checkout → Install → Lint → Test → Deploy
  (Node)    (Node)  (Node) (Node)  (Node)
    ↓         ↓       ↓      ↓       ↓
   next      next    next   next   null
```

### 5. Native Lists: LogViewer
**Purpose**: Store and search logs efficiently
**Location**: `data_structures/log_viewer.py`
**Key Operations**:
- `add_log()`: Add log entry - O(1)
- `search_logs(query)`: Search messages - O(n)
- `filter_by_level()`: Filter by log level - O(n)
- `filter_multiple()`: Filter by multiple criteria - O(n)
- `get_recent_logs()`: Get newest entries - O(k)

**Features**:
- Full-text search support
- MultiCriteria filtering
- Date range queries
- Export capabilities (JSON, text)

## Object-Oriented Design

### Class Hierarchy

```
PipelineSimulator
├── ExecutionAgentArray (composition)
├── JobQueue (composition)
├── RollbackStack (composition)
├── PipelineLinkedList (composition)
├── LogViewer (composition)
├── Agent[] (composition)
├── Job (association)
└── PipelineStage[] (composition)

Agent
├── agent_id: str
├── agent_type: str
├── status: str (idle, busy, error)
├── current_job_id: Optional[str]
└── Methods: assign_job(), complete_job()

Job
├── job_id: str
├── project_name: str
├── status: JobStatus (enum)
├── stages_completed: dict[str, bool]
└── Methods: start_execution(), complete(), get_progress()

PipelineStage
├── name: str
├── status: StageStatus (enum)
├── logs: list[str]
├── duration: float
└── Methods: start(), simulate_execution(), complete()

LogEntry
├── timestamp: datetime
├── level: LogLevel (enum)
├── source: str
├── message: str
└── job_id: str
```

## State Management Flow

### Streamlit Session State
```python
st.session_state = {
    "simulator": PipelineSimulator(),  # Main instance
    "job_count": 0,                     # Total jobs submitted
    "auto_refresh": False               # Auto-refresh flag
}
```

### State Persistence
- Session state survives page reruns
- Simulator instance maintained throughout session
- All data structures preserve state between interactions

## Job Execution Flow

```
Submit Job
    ↓
Job → Queue (FIFO)
    ↓
Assign to Agent
    ↓
Execute Stages: Checkout → Install → Lint → Test → Deploy
    ↓
Each Stage:
  1. Start execution
  2. Simulate work (random success/failure)
  3. Generate logs
  4. Record duration
    ↓
On Success:
  - Create ProductionVersion
  - Push to RollbackStack
  - Mark job as passed
    ↓
On Failure:
  - Mark job as failed
  - Record error
  - Agent released
```

## Emergency Rollback Mechanism

```
Current Version (Active)
    ↓
User clicks "Emergency Rollback"
    ↓
rollback_stack.rollback_to_previous()
    ↓
Pop current version from stack
    ↓
Mark as "rolled_back"
    ↓
Get previous version (now top of stack)
    ↓
Mark as "active"
    ↓
Update _current_version
    ↓
Record in rollback history
```

## Agent Assignment Strategy

```
Available Agents Detection:
  for each agent:
    if agent.status == "idle":
      AVAILABLE

Queue Processing:
  while queue not empty AND agents available:
    job = queue.dequeue()        # O(1)
    for agent in active_agents:  # O(4)
      if agent.is_available():
        agent.assign_job(job)
        execute(job)
        break
```

## Type Hints and Signatures

### Key Methods

```python
# Array
def get_agent_at(self, index: int) -> Optional[str]: ...

# Queue
def enqueue(self, job: BuildJob) -> None: ...
def dequeue(self) -> Optional[BuildJob]: ...

# Stack
def push(self, version: ProductionVersion) -> bool: ...
def rollback_to_previous(self) -> Optional[ProductionVersion]: ...

# Linked List
def get_next_stage(self, current_stage: StageType) -> Optional[Node]: ...

# Simulator
def submit_job(self, project_name: str, branch: str = "main") -> str: ...
def emergency_rollback(self) -> Optional[str]: ...
```

## Error Handling

### Graceful Degradation
- Missing agent → Skip job assignment
- Queue overflow → Maintain max size
- Stack full → Remove oldest version
- Stage failure → Continue or rollback
- Invalid search → Return empty list

### Validation
- Job ID uniqueness
- Agent type validation
- Stage name verification
- Log level checking

## Performance Analysis

### Time Complexity
| Operation | Data Structure | Complexity |
|-----------|-----------------|------------|
| Submit Job | Queue | O(1) |
| Assign Job to Agent | Array | O(n) |
| Get Job Position | Queue | O(n) |
| Traverse Pipeline | Linked List | O(5) |
| Search Logs | List | O(n) |
| Filter Logs | List | O(n) |
| Rollback | Stack | O(1) |

### Space Complexity
| Structure | Complexity |
|-----------|------------|
| Agents Array | O(4) - Fixed |
| Job Queue | O(queue_size) |
| Version Stack | O(50) - Limited |
| Logs | O(10000) - Limited |
| Pipeline | O(5) - Fixed |

## SOLID Principles Implementation

### Single Responsibility
- Each class has one reason to change
- Data structures independent of business logic
- UI components separate from simulation

### Open/Closed
- Extensible pipeline stages
- New agent types easily added
- Custom log filters implementable

### Liskov Substitution
- LogEntry standardized format
- Job and Job abstract similar behaviors
- Agent status consistent interface

### Interface Segregation
- LogViewer focused on logging
- Queue focused on job management
- Stack focused on version management

### Dependency Inversion
- UI depends on Simulator abstraction
- Simulator depends on data structure interfaces
- No circular dependencies

## Extensibility Points

### Future Enhancements
1. **Database Integration**: Replace in-memory storage
2. **Distributed Agents**: Remote agent execution
3. **Parallel Stages**: Non-sequential pipeline
4. **Webhooks**: External notifications
5. **Custom Metrics**: Performance monitoring
6. **Persistent Storage**: Save/load state
7. **API Server**: REST API endpoints
8. **Advanced Scheduling**: Job priority queue

## Testing Strategy

### Unit Testing
- Data structure operations
- Job state transitions
- Agent lifecycle

### Integration Testing
- Job through pipeline
- Multiple agents
- Rollback scenarios

### UI Testing
- Component rendering
- State persistence
- Button functionality

## Documentation Standards

### Docstring Format
```python
def method_name(param1: Type1, param2: Type2) -> ReturnType:
    """
    Brief description of what the method does.

    Args:
        param1: Description of param1.
        param2: Description of param2.

    Returns:
        Description of return value.
    """
```

### Code Comments
- Explain "why" not "what"
- Complex logic annotated
- Assumptions documented

## Security Considerations

### Current Implementation
- No authentication required (single-user)
- No data validation for injection attacks
- In-memory storage (no persistence)

### Production Hardening
- Add authentication/authorization
- Input validation and sanitization
- Database encryption
- API rate limiting
- Audit logging
