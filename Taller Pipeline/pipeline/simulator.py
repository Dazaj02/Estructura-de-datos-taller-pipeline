"""
Simulator module for CI/CD Pipeline Simulator.

Main orchestration engine for the pipeline simulator.
"""

from __future__ import annotations

import random
from datetime import datetime
from typing import Optional

from data_structures.array import ExecutionAgentArray
from data_structures.linked_list import PipelineLinkedList
from data_structures.log_viewer import LogLevel, LogViewer
from data_structures.queue import BuildJob, JobQueue
from data_structures.stack import ProductionVersion, RollbackStack
from pipeline.agent import Agent
from pipeline.job import Job, JobStatus
from pipeline.stage import PipelineStage


class PipelineSimulator:
    """
    Main orchestration engine for the CI/CD Pipeline Simulator.

    Manages agents, queued build jobs, pipeline stages, production versions,
    and all user-facing activity logs.
    """

    def __init__(self) -> None:
        """Initialize the pipeline simulator."""
        self.agents = ExecutionAgentArray()
        self.job_queue = JobQueue()
        self.pipeline = PipelineLinkedList()
        self.rollback_stack = RollbackStack()
        self.log_viewer = LogViewer()

        self._active_agents: dict[str, Agent] = {}
        self._completed_jobs: list[Job] = []
        self._failed_jobs: list[Job] = []
        self._current_version: Optional[ProductionVersion] = None
        self._version_counter = 0

        self._initialize_agents()
        self._pipeline_stages: dict[str, PipelineStage] = {
            "Checkout": PipelineStage("Checkout", "Clone repository", 5.0, 0.0),
            "Install": PipelineStage("Install", "Install dependencies", 10.0, 0.05),
            "Lint": PipelineStage("Lint", "Run style and static checks", 8.0, 0.10),
            "Test": PipelineStage("Test", "Execute automated test suites", 15.0, 0.15),
            "Deploy": PipelineStage("Deploy", "Promote build to production", 12.0, 0.05),
        }

        self.log_viewer.add_log(
            "Pipeline simulator initialized successfully.",
            LogLevel.INFO,
            "Simulator",
        )

    def _initialize_agents(self) -> None:
        """Initialize the fixed execution agents array."""
        for index, agent_type in enumerate(self.agents.get_agents(), start=1):
            agent_id = f"agent-{index}"
            self._active_agents[agent_id] = Agent(agent_id, agent_type)

        self.log_viewer.add_log(
            f"Initialized {len(self._active_agents)} execution agents.",
            LogLevel.INFO,
            "Simulator",
        )

    def submit_job(
        self,
        project_name: str,
        branch: str = "main",
        commit_hash: str = "",
    ) -> str:
        """
        Submit a new build job into the FIFO queue.

        Args:
            project_name: Name of the project.
            branch: Git branch to build.
            commit_hash: Git commit hash.

        Returns:
            Generated job identifier.
        """
        job_id = (
            f"job-{datetime.now().strftime('%Y%m%d%H%M%S')}-"
            f"{random.randint(1000, 9999)}"
        )
        build_job = BuildJob(job_id, project_name, branch, commit_hash)
        build_job.status = JobStatus.QUEUED.value
        self.job_queue.enqueue(build_job)

        self.log_viewer.add_log(
            f"Queued build job for {project_name} on branch {branch}.",
            LogLevel.INFO,
            "JobQueue",
            job_id,
        )
        return job_id

    def get_queued_jobs(self) -> list[BuildJob]:
        """
        Get all jobs currently waiting in the queue.

        Returns:
            List of queued build jobs in FIFO order.
        """
        return self.job_queue.get_all_jobs()

    def assign_jobs_to_agents(self) -> int:
        """
        Process the next execution batch.

        Each available agent receives at most one queued job per batch. Jobs are
        dequeued in FIFO order and executed immediately for simulation purposes.

        Returns:
            Number of jobs processed.
        """
        processed_jobs = 0

        for agent_id, agent in self._active_agents.items():
            if not agent.is_available():
                continue

            queued_job = self.job_queue.dequeue()
            if queued_job is None:
                break

            job = Job(
                queued_job.job_id,
                queued_job.project_name,
                queued_job.branch,
                queued_job.commit_hash,
                created_at=queued_job.created_at,
                status=JobStatus.QUEUED,
            )

            if not agent.assign_job(job.job_id):
                continue

            job.start_execution(agent_id)
            self.log_viewer.add_log(
                f"Assigned {job.job_id} to {agent_id}.",
                LogLevel.INFO,
                "JobAssignment",
                job.job_id,
            )
            self._execute_job(job, agent_id)
            processed_jobs += 1

        return processed_jobs

    def _execute_job(self, job: Job, agent_id: str) -> None:
        """
        Execute a job through the linked list pipeline.

        Args:
            job: Job being executed.
            agent_id: Execution agent identifier.
        """
        self.log_viewer.add_log(
            f"Starting execution of {job.job_id} on {agent_id}.",
            LogLevel.INFO,
            "Execution",
            job.job_id,
        )

        pipeline_node = self.pipeline.get_head()
        success = True

        while pipeline_node is not None and success:
            stage_name = pipeline_node.stage_type.value
            stage = self._pipeline_stages.get(stage_name)

            if stage is None:
                pipeline_node = pipeline_node.next
                continue

            stage.reset()
            success = stage.simulate_execution()

            for log_message in stage.logs:
                if log_message.startswith("FAILED:"):
                    level = LogLevel.ERROR
                elif log_message.startswith("SUCCESS:"):
                    level = LogLevel.SUCCESS
                else:
                    level = LogLevel.INFO
                self.log_viewer.add_log(
                    log_message,
                    level,
                    f"Stage:{stage_name}",
                    job.job_id,
                )

            job.mark_stage_complete(stage_name, success)

            if not success:
                job.set_error(stage.error_message)
                self.log_viewer.add_log(
                    f"{job.job_id} failed during the {stage_name} stage.",
                    LogLevel.ERROR,
                    "Execution",
                    job.job_id,
                )

            pipeline_node = pipeline_node.next

        job.complete(success)

        agent = self._active_agents.get(agent_id)
        if agent is not None:
            agent.complete_job(success)

        if success:
            self._completed_jobs.append(job)
            self.log_viewer.add_log(
                f"SUCCESS: {job.job_id} completed in {job.duration:.2f}s.",
                LogLevel.SUCCESS,
                "Execution",
                job.job_id,
            )
            self._create_production_version(job)
            return

        self._failed_jobs.append(job)
        self.log_viewer.add_log(
            f"FAILED: {job.job_id} did not complete successfully.",
            LogLevel.ERROR,
            "Execution",
            job.job_id,
        )

    def _create_production_version(self, job: Job) -> None:
        """
        Create a new production version after a successful deployment.

        Args:
            job: Successful pipeline job.
        """
        self._version_counter += 1
        version_tag = f"v1.0.{self._version_counter}"

        if self._current_version is not None:
            self._current_version.status = "available"

        version = ProductionVersion(
            f"ver-{self._version_counter}",
            version_tag,
            job.job_id,
            job.commit_hash,
        )
        self.rollback_stack.push(version)
        self._current_version = version

        self.log_viewer.add_log(
            f"Deployed production version {version_tag}.",
            LogLevel.SUCCESS,
            "Deployment",
            job.job_id,
        )

    def emergency_rollback(self) -> Optional[str]:
        """
        Roll back production to the previous version.

        Returns:
            The version tag restored after rollback, or None when rollback is not
            possible.
        """
        previous = self.rollback_stack.rollback_to_previous()
        if previous is None:
            self.log_viewer.add_log(
                "Rollback failed because there is no previous version.",
                LogLevel.ERROR,
                "Rollback",
            )
            return None

        self._current_version = previous
        self.log_viewer.add_log(
            f"Rolled production back to {previous.version_tag}.",
            LogLevel.WARNING,
            "Rollback",
        )
        return previous.version_tag

    def get_agent_status(self) -> dict[str, dict]:
        """
        Get the current state of all execution agents.

        Returns:
            Dictionary keyed by agent identifier.
        """
        return {
            agent_id: agent.get_info()
            for agent_id, agent in self._active_agents.items()
        }

    def get_pipeline_stages(self) -> list[dict]:
        """
        Get all pipeline stage snapshots.

        Returns:
            List of stage information dictionaries.
        """
        return [stage.get_info() for stage in self._pipeline_stages.values()]

    def get_completed_jobs(self) -> list[dict]:
        """
        Get all completed jobs.

        Returns:
            List of completed job information.
        """
        return [job.get_info() for job in self._completed_jobs]

    def get_failed_jobs(self) -> list[dict]:
        """
        Get all failed jobs.

        Returns:
            List of failed job information.
        """
        return [job.get_info() for job in self._failed_jobs]

    def get_current_version(self) -> Optional[dict]:
        """
        Get the currently active production version.

        Returns:
            Current production version information or None.
        """
        if self._current_version is None:
            return None

        return {
            "version_id": self._current_version.version_id,
            "version_tag": self._current_version.version_tag,
            "build_id": self._current_version.build_id,
            "commit_hash": self._current_version.commit_hash,
            "deployed_at": self._current_version.deployed_at.isoformat(),
            "status": self._current_version.status,
        }

    def get_deployed_versions(self) -> list[dict]:
        """
        Get every version currently tracked by the rollback stack.

        Returns:
            List of deployment history records.
        """
        return [
            {
                "version_id": version.version_id,
                "version_tag": version.version_tag,
                "build_id": version.build_id,
                "commit_hash": version.commit_hash,
                "deployed_at": version.deployed_at.isoformat(),
                "status": version.status,
            }
            for version in self.rollback_stack.get_all_versions()
        ]

    def get_rollback_history(self) -> list[tuple[str, str]]:
        """
        Get rollback history pairs.

        Returns:
            List of tuples containing (from_version, to_version).
        """
        return self.rollback_stack.get_rollback_history()

    def get_statistics(self) -> dict:
        """
        Get aggregated simulator statistics.

        Returns:
            Dictionary with queue, execution, deployment, and logging metrics.
        """
        queued_jobs = self.job_queue.size()
        completed_jobs = len(self._completed_jobs)
        failed_jobs = len(self._failed_jobs)
        processed_jobs = completed_jobs + failed_jobs
        submitted_jobs = processed_jobs + queued_jobs
        success_rate = (
            completed_jobs / processed_jobs * 100 if processed_jobs > 0 else 0.0
        )

        return {
            "submitted_jobs": submitted_jobs,
            "total_jobs": submitted_jobs,
            "processed_jobs": processed_jobs,
            "completed_jobs": completed_jobs,
            "failed_jobs": failed_jobs,
            "queued_jobs": queued_jobs,
            "success_rate": success_rate,
            "total_agents": len(self._active_agents),
            "available_agents": sum(
                1 for agent in self._active_agents.values() if agent.is_available()
            ),
            "log_count": self.log_viewer.get_logs_count(),
            "deployed_versions": len(self.rollback_stack.get_all_versions()),
            "rollback_count": len(self.rollback_stack.get_rollback_history()),
        }

    def reset_simulator(self) -> None:
        """Reset all simulator state back to the initial configuration."""
        self.job_queue.clear()
        self._completed_jobs.clear()
        self._failed_jobs.clear()
        self.rollback_stack.clear()
        self.log_viewer.clear_logs()
        self._current_version = None
        self._version_counter = 0

        for agent in self._active_agents.values():
            agent.status = "idle"
            agent.current_job_id = None
            agent.jobs_completed = 0
            agent.jobs_failed = 0
            agent.cpu_load = 0
            agent.memory_usage = 50

        for stage in self._pipeline_stages.values():
            stage.reset()

        self.pipeline.reset_pipeline()
        self.log_viewer.add_log(
            "Simulator reset successfully.",
            LogLevel.INFO,
            "Simulator",
        )

    def get_recent_logs(self, count: int = 100) -> list[str]:
        """
        Get recent log entries as formatted strings.

        Args:
            count: Number of recent logs to return.

        Returns:
            List of formatted log lines.
        """
        return [str(log) for log in self.log_viewer.get_recent_logs(count)]
