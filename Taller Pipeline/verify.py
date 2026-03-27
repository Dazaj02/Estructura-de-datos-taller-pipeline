"""
Verification script to ensure all modules can be imported correctly.
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def verify_imports():
    """Verify all modules can be imported."""
    try:
        print("Verifying imports...")
        
        # Data structures
        from data_structures.array import ExecutionAgentArray
        print("✓ ExecutionAgentArray imported")
        
        from data_structures.queue import JobQueue, BuildJob
        print("✓ JobQueue and BuildJob imported")
        
        from data_structures.stack import RollbackStack, ProductionVersion
        print("✓ RollbackStack and ProductionVersion imported")
        
        from data_structures.linked_list import PipelineLinkedList, StageType, Node
        print("✓ PipelineLinkedList imported")
        
        from data_structures.log_viewer import LogViewer, LogLevel, LogEntry
        print("✓ LogViewer imported")
        
        # Pipeline
        from pipeline.agent import Agent
        print("✓ Agent imported")
        
        from pipeline.job import Job, JobStatus
        print("✓ Job imported")
        
        from pipeline.stage import PipelineStage, StageStatus
        print("✓ PipelineStage imported")
        
        from pipeline.simulator import PipelineSimulator
        print("✓ PipelineSimulator imported")
        
        # UI (optional - requires streamlit)
        try:
            from ui.dashboard import render_agent_dashboard
            print("✓ Dashboard UI imported")
        except ImportError as e:
            print("⚠ Dashboard UI requires streamlit")
        
        print("\n✅ All core modules imported successfully!")
        
        # Quick functionality test
        print("\nTesting basic functionality...")
        
        # Test Array
        agents = ExecutionAgentArray()
        print(f"✓ Agents initialized: {agents.get_agents()}")
        
        # Test Queue
        queue = JobQueue()
        job = BuildJob("test-1", "test-project")
        queue.enqueue(job)
        print(f"✓ Job enqueued: {queue.peek().project_name}")
        
        # Test Stack
        stack = RollbackStack()
        version = ProductionVersion("v1", "v1.0.0", "job-1")
        stack.push(version)
        print(f"✓ Version pushed: {stack.peek().version_tag}")
        
        # Test Linked List
        pipeline = PipelineLinkedList()
        print(f"✓ Pipeline created with {pipeline.get_total_stages()} stages")
        
        # Test Log Viewer
        logs = LogViewer()
        logs.add_log("Test message")
        print(f"✓ Logs: {logs.get_logs_count()} entries")
        
        print("\n✅ All basic functionality tests passed!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    success = verify_imports()
    sys.exit(0 if success else 1)
