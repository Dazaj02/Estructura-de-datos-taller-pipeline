# CI/CD Pipeline Simulator

This is a comprehensive CI/CD pipeline simulator built with Python, implementing SOLID principles and advanced data structures.

## Features

### Data Structures
- **Array**: Fixed-size array for managing execution agents (Ubuntu, Windows, macOS, Alpine)
- **Queue (FIFO)**: Manages incoming build jobs in first-in-first-out order
- **Stack (LIFO)**: Emergency rollback system for production versions
- **Singly Linked List**: Pipeline stages connected in sequence (Checkout → Install → Lint → Test → Deploy)
- **Native Lists**: Real-time log viewer with filtering and search capabilities

### Key Features
- Multi-agent job distribution system
- Real-time pipeline execution monitoring
- Emergency rollback capabilities
- Comprehensive logging system
- Job statistics and analytics
- Export capabilities (JSON, TXT)

## Project Structure

```
pipeline_simulator/
├── main.py                          # Main Streamlit application
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── data_structures/
│   ├── __init__.py
│   ├── array.py                     # Execution agents array
│   ├── queue.py                     # Job queue (FIFO)
│   ├── stack.py                     # Rollback stack (LIFO)
│   ├── linked_list.py               # Pipeline stages linked list
│   └── log_viewer.py                # Log management system
├── pipeline/
│   ├── __init__.py
│   ├── agent.py                     # Agent implementation
│   ├── job.py                       # Job implementation
│   ├── stage.py                     # Pipeline stage implementation
│   └── simulator.py                 # Main simulator orchestration
└── ui/
    ├── __init__.py
    ├── dashboard.py                 # Dashboard UI components
    ├── pipeline_viz.py              # Pipeline visualization
    └── log_console.py               # Log console UI
```

## Installation

1. Install Python 3.8+
2. Install required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the Streamlit application:

```bash
streamlit run main.py
```

The application will open in your default web browser at `http://localhost:8501`

## Usage Guide

### Submitting Jobs

1. Navigate to the sidebar on the left
2. Enter project details:
   - **Project Name**: Name of your project
   - **Branch**: Git branch to build (default: main)
   - **Commit Hash**: Git commit hash
3. Click **Submit Job** button

### Processing Jobs

1. Click **Process Jobs** to assign pending jobs to available agents
2. Jobs are distributed using a FIFO queue
3. Each job executes through the pipeline stages

### Emergency Rollback

1. Click **Emergency Rollback** to revert to the previous production version
2. The system uses a LIFO stack to manage versions
3. Rollback history is tracked and displayed

### Monitoring

- **Dashboard**: View agent status, job queue, and statistics
- **Pipeline**: Monitor pipeline stages and execution flow
- **Jobs**: Detailed view of all jobs (running, completed, failed)
- **Logs**: Real-time log viewing with filtering and search
- **Export**: Export logs and data in various formats

## Architecture Highlights

### Object-Oriented Design
- Each data structure is encapsulated in its own class
- Clear separation of concerns between logic and UI
- Type hints throughout for code clarity

### State Management
- Uses Streamlit `session_state` for data persistence
- Simulator instance maintained across reruns
- Efficient state updates

### Code Quality
- Comprehensive docstrings for all classes and methods
- Type hints for all function parameters and return values
- Clean, readable variable naming in English
- SOLID principles followed throughout

### Data Structures

#### Array (ExecutionAgentArray)
```python
agents = ExecutionAgentArray()
agent_names = agents.get_agents()  # Get all agent names
status = agents.get_agent_status("Ubuntu")  # Get agent status
```

#### Queue (JobQueue)
```python
job_queue = JobQueue()
job_queue.enqueue(job)  # Add job (FIFO)
next_job = job_queue.dequeue()  # Remove first job
position = job_queue.get_job_position(job_id)  # Get job position
```

#### Stack (RollbackStack)
```python
rollback_stack = RollbackStack()
rollback_stack.push(version)  # Push version (LIFO)
previous = rollback_stack.rollback_to_previous()  # Rollback
history = rollback_stack.get_rollback_history()  # Get history
```

#### Linked List (PipelineLinkedList)
```python
pipeline = PipelineLinkedList()
stages = pipeline.get_all_stages()  # Get all stages
next_stage = pipeline.get_next_stage(current_stage)  # Get next stage
```

#### Native List (LogViewer)
```python
log_viewer = LogViewer()
log_viewer.add_log("message")  # Add log
results = log_viewer.search_logs("search_term")  # Search
filtered = log_viewer.filter_by_level(LogLevel.ERROR)  # Filter
```

## Pipeline Stages

1. **Checkout**: Clone repository (5s)
2. **Install**: Install dependencies (10s)
3. **Lint**: Code style checking (8s)
4. **Test**: Run unit tests (15s)
5. **Deploy**: Deploy to production (12s)

Each stage can fail with a configurable failure rate, simulating real pipeline behavior.

## API Examples

### Submitting a Job
```python
job_id = simulator.submit_job(
    project_name="my-app",
    branch="develop",
    commit_hash="abc123def456"
)
```

### Getting Job Status
```python
completed_jobs = simulator.get_completed_jobs()
for job in completed_jobs:
    print(f"Job {job['job_id']}: {job['status']}")
```

### Executing Emergency Rollback
```python
version = simulator.emergency_rollback()
if version:
    print(f"Rolled back to {version}")
```

### Searching Logs
```python
logs = simulator.log_viewer.search_logs("error")
for log in logs:
    print(log)
```

## Performance Considerations

- **Queue**: O(1) enqueue/dequeue operations
- **Stack**: O(1) push/pop operations
- **Linked List**: O(n) traversal for stage management
- **Search**: Linear search in log viewer (optimizable with indexing)

## Future Enhancements

- Database integration for persistence
- Advanced scheduling algorithms
- Performance profiling and optimization
- Custom pipeline stage creation
- Webhook notifications
- Container-based agent execution
- Multi-stage parallelization

## Technical Requirements Met

✅ Array for fixed execution agents
✅ Queue for FIFO job management
✅ Stack for emergency rollbacks
✅ Singly linked list for pipeline stages
✅ Native lists for log management
✅ OOP design with encapsulation
✅ Type hinting throughout
✅ Comprehensive docstrings
✅ Streamlit session state management
✅ Modular structure (logic separated from UI)
✅ Production-ready code quality

## License

This project is provided as-is for educational purposes.

## Support

For issues or questions, refer to the inline code documentation and docstrings.
