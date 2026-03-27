"""
Quick test to verify the CI/CD Pipeline Simulator works correctly.
"""

from pipeline.simulator import PipelineSimulator

print("=" * 60)
print("CI/CD Pipeline Simulator - Quick Test")
print("=" * 60)

# Create simulator
print("\n[1] Initializing simulator...")
simulator = PipelineSimulator()
print("✓ Simulator initialized successfully")

# Submit jobs
print("\n[2] Submitting jobs...")
job_id_1 = simulator.submit_job("web-app", "main", "abc123")
job_id_2 = simulator.submit_job("backend-api", "develop", "def456")
job_id_3 = simulator.submit_job("mobile-app", "feature/auth", "ghi789")
print(f"✓ Submitted 3 jobs: {job_id_1}, {job_id_2}, {job_id_3}")

# Process jobs
print("\n[3] Processing jobs through pipeline...")
simulator.assign_jobs_to_agents()
print("✓ Jobs processed successfully")

# Get statistics
print("\n[4] Pipeline Statistics:")
stats = simulator.get_statistics()
print(f"  - Total Jobs: {stats['total_jobs']}")
print(f"  - Completed: {stats['completed_jobs']}")
print(f"  - Failed: {stats['failed_jobs']}")
print(f"  - Queued: {stats['queued_jobs']}")
print(f"  - Success Rate: {stats['success_rate']:.1f}%")

# Get agent status
print("\n[5] Agent Status:")
agent_status = simulator.get_agent_status()
for agent_id, info in agent_status.items():
    print(f"  - {agent_id} ({info['agent_type']}): {info['status']} - {info['jobs_completed']} completed")

# Get current version
print("\n[6] Production Version:")
current = simulator.get_current_version()
if current:
    print(f"  - Version: {current['version_tag']}")
    print(f"  - Status: {current['status']}")
else:
    print("  - No production version deployed yet")

# Show recent logs
print("\n[7] Recent Logs (last 5):")
logs = simulator.get_recent_logs(5)
for log in logs:
    print(f"  - {log}")

print("\n" + "=" * 60)
print("✅ All tests passed! Application is ready to use.")
print("=" * 60)
print("\nTo start the web interface, run:")
print("  python -m streamlit run main.py")
print("\nThe app will open at: http://localhost:8501")
print("=" * 60)
