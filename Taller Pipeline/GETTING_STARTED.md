# CI/CD Pipeline Simulator - Getting Started

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
streamlit run main.py
```

The app will open automatically at `http://localhost:8501`

## Project Contents

### Data Structures (data_structures/)
- **array.py**: ExecutionAgentArray - Fixed array of execution agents
- **queue.py**: JobQueue - FIFO queue for build jobs
- **stack.py**: RollbackStack - LIFO stack for emergency rollbacks
- **linked_list.py**: PipelineLinkedList - Sequential pipeline stages
- **log_viewer.py**: LogViewer - Real-time log management with filtering

### Pipeline Logic (pipeline/)
- **agent.py**: Agent class for managing execution agents
- **job.py**: Job class representing build jobs
- **stage.py**: PipelineStage class for individual stages
- **simulator.py**: PipelineSimulator - Main orchestration engine

### User Interface (ui/)
- **dashboard.py**: Agent dashboard and job queue display
- **pipeline_viz.py**: Pipeline stages visualization
- **log_console.py**: Real-time log console with filters

### Entry Point
- **main.py**: Main Streamlit application with tabs and controls

## Usage

1. **Submit Jobs**: Use the sidebar to submit new build jobs
2. **Process Jobs**: Click "Process Jobs" to assign jobs to agents
3. **Monitor**: Check Dashboard, Pipeline, and Logs tabs
4. **Rollback**: Use "Emergency Rollback" for version rollback
5. **Export**: Export logs and data from the Export tab

## Key Data Structures

### Array (Agents)
- 4 predefined agents: Ubuntu, Windows, macOS, Alpine
- Fixed size, constant-time access
- Tracks agent status and load

### Queue (Jobs)
- FIFO ordering for fair job processing
- Tracks job position in queue
- Supports job removal

### Stack (Versions)
- LIFO stack for emergency rollbacks
- Maintains rollback history
- Limited stack size (50 versions)

### Linked List (Pipeline)
- 5 sequential stages: Checkout → Install → Lint → Test → Deploy
- Node-based navigation
- Stage status tracking

### Lists (Logs)
- Dynamic log storage
- Search by query/level/source
- Export capabilities

## Features

✨ **Multi-Agent Execution**: Distribute jobs across 4 different agent types
✨ **Job Queue**: FIFO processing with queue position tracking
✨ **Emergency Rollback**: LIFO-based version rollback system
✨ **Pipeline Monitoring**: Visual pipeline flow with stage status
✨ **Real-time Logs**: Searchable and filterable log viewer
✨ **Statistics**: Complete job and agent statistics
✨ **Data Export**: Export logs and data as JSON or text

## System Requirements

- Python 3.8+
- Streamlit 1.28+
- pandas 2.0+

## Troubleshooting

**Issue**: "ModuleNotFoundError: No module named 'streamlit'"
- Solution: Run `pip install -r requirements.txt`

**Issue**: Port 8501 already in use
- Solution: Run `streamlit run main.py --server.port 8502`

**Issue**: Jobs not processing
- Solution: Use "Process Jobs" button in sidebar to assign jobs to agents
