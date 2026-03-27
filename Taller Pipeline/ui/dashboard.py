"""
Dashboard UI components for the Streamlit interface.
"""

from __future__ import annotations

import streamlit as st

from pipeline.simulator import PipelineSimulator
from ui.common import build_status_badge, format_status, format_timestamp


def _render_agent_card(agent_info: dict) -> None:
    """
    Render a detailed card for one execution agent.

    Args:
        agent_info: Dictionary containing the agent snapshot.
    """
    st.markdown(
        f"#### {agent_info['agent_type']}  \n`{agent_info['agent_id']}`",
    )
    st.markdown(build_status_badge(agent_info["status"]), unsafe_allow_html=True)

    load_column, memory_column = st.columns(2)
    with load_column:
        st.caption("CPU load")
        st.progress(max(0.0, min(agent_info["cpu_load"] / 100, 1.0)))
        st.caption(f"{agent_info['cpu_load']}%")

    with memory_column:
        st.caption("Memory usage")
        st.progress(max(0.0, min(agent_info["memory_usage"] / 100, 1.0)))
        st.caption(f"{agent_info['memory_usage']}%")

    st.write(
        f"Current assignment: `{agent_info['current_job_id'] or 'No active job'}`"
    )
    metric_left, metric_right = st.columns(2)
    metric_left.metric("Completed", agent_info["jobs_completed"])
    metric_right.metric("Failed", agent_info["jobs_failed"])


def render_agent_dashboard(simulator: PipelineSimulator) -> None:
    """
    Render the execution agents dashboard.

    Args:
        simulator: Pipeline simulator instance.
    """
    st.subheader("Execution Agents")
    st.caption("The fixed execution agents array tracks availability and load in real time.")

    agent_status = simulator.get_agent_status()
    if not agent_status:
        st.warning("No execution agents are available.")
        return

    total_agents = len(agent_status)
    busy_agents = sum(1 for item in agent_status.values() if item["status"] == "busy")
    idle_agents = sum(1 for item in agent_status.values() if item["status"] == "idle")
    error_agents = sum(1 for item in agent_status.values() if item["status"] == "error")

    summary_columns = st.columns(4)
    summary_columns[0].metric("Total agents", total_agents)
    summary_columns[1].metric("Idle", idle_agents)
    summary_columns[2].metric("Busy", busy_agents)
    summary_columns[3].metric("Errors", error_agents)

    card_columns = st.columns(2)
    for index, (_, agent_info) in enumerate(sorted(agent_status.items())):
        with card_columns[index % 2]:
            with st.container(border=True):
                _render_agent_card(agent_info)


def render_job_queue(simulator: PipelineSimulator) -> None:
    """
    Render the queued build jobs panel.

    Args:
        simulator: Pipeline simulator instance.
    """
    st.subheader("Build Queue")
    st.caption("Jobs wait in FIFO order until an execution batch is triggered.")

    queued_jobs = simulator.get_queued_jobs()
    stats = simulator.get_statistics()

    summary_columns = st.columns(3)
    summary_columns[0].metric("Queued jobs", len(queued_jobs))
    summary_columns[1].metric("Processed jobs", stats["processed_jobs"])
    summary_columns[2].metric("Success rate", f"{stats['success_rate']:.1f}%")

    if not queued_jobs:
        st.success("The queue is empty.")
        return

    for position, job in enumerate(queued_jobs, start=1):
        with st.container(border=True):
            head_column, meta_column = st.columns([2, 1])
            with head_column:
                st.markdown(f"**#{position} {job.project_name}**")
                st.caption(
                    f"Branch: `{job.branch}` | Commit: `{job.commit_hash or 'HEAD'}`"
                )
            with meta_column:
                st.markdown(build_status_badge(job.status), unsafe_allow_html=True)

            st.write(f"Job ID: `{job.job_id}`")
            st.write(
                f"Queued at: {job.created_at.strftime('%Y-%m-%d %H:%M:%S')}"
            )


def render_job_statistics(simulator: PipelineSimulator) -> None:
    """
    Render job execution statistics and recent outcomes.

    Args:
        simulator: Pipeline simulator instance.
    """
    st.subheader("Execution Summary")
    stats = simulator.get_statistics()

    summary_columns = st.columns(4)
    summary_columns[0].metric("Submitted jobs", stats["submitted_jobs"])
    summary_columns[1].metric("Completed", stats["completed_jobs"])
    summary_columns[2].metric("Failed", stats["failed_jobs"])
    summary_columns[3].metric("Log entries", stats["log_count"])

    completed_jobs = simulator.get_completed_jobs()
    failed_jobs = simulator.get_failed_jobs()

    left_column, right_column = st.columns(2)

    with left_column:
        st.markdown("#### Recent successful jobs")
        if not completed_jobs:
            st.info("No successful jobs yet.")
        for job in completed_jobs[-5:]:
            with st.expander(f"{job['project_name']} ({job['job_id']})", expanded=False):
                st.write(f"Status: {format_status(job['status'])}")
                st.write(f"Agent: `{job['assigned_agent']}`")
                st.write(f"Duration: {job['duration']:.2f}s")
                st.write(f"Started: {format_timestamp(job['started_at'])}")
                st.write(f"Completed: {format_timestamp(job['completed_at'])}")
                st.write(f"Branch: `{job['branch']}`")
                st.write(f"Commit: `{job['commit_hash'] or 'HEAD'}`")
                st.write("Stages:")
                for stage_name, completed in job["stages_completed"].items():
                    marker = "[x]" if completed else "[ ]"
                    st.write(f"{marker} {stage_name}")

    with right_column:
        st.markdown("#### Recent failed jobs")
        if not failed_jobs:
            st.info("No failed jobs yet.")
        for job in failed_jobs[-5:]:
            with st.expander(f"{job['project_name']} ({job['job_id']})", expanded=False):
                st.write(f"Status: {format_status(job['status'])}")
                st.write(f"Agent: `{job['assigned_agent']}`")
                st.write(f"Started: {format_timestamp(job['started_at'])}")
                st.write(f"Completed: {format_timestamp(job['completed_at'])}")
                st.write(f"Branch: `{job['branch']}`")
                st.write(f"Commit: `{job['commit_hash'] or 'HEAD'}`")
                st.error(job["error_message"] or "The job failed before a detailed error was recorded.")


def render_production_versions(simulator: PipelineSimulator) -> None:
    """
    Render production version and rollback information.

    Args:
        simulator: Pipeline simulator instance.
    """
    st.subheader("Production Versions")
    st.caption("The rollback stack keeps the most recent deployment at the top.")

    current_version = simulator.get_current_version()
    deployed_versions = simulator.get_deployed_versions()
    rollback_history = simulator.get_rollback_history()

    current_column, history_column = st.columns(2)

    with current_column:
        st.markdown("#### Active production version")
        if current_version is None:
            st.info("No production version has been deployed yet.")
        else:
            with st.container(border=True):
                st.write(f"Version: `{current_version['version_tag']}`")
                st.write(f"Build job: `{current_version['build_id']}`")
                st.write(f"Commit: `{current_version['commit_hash'] or 'HEAD'}`")
                st.write(
                    f"Deployed at: {format_timestamp(current_version['deployed_at'])}"
                )
                st.markdown(
                    build_status_badge(current_version["status"]),
                    unsafe_allow_html=True,
                )

    with history_column:
        st.markdown("#### Rollback history")
        if not rollback_history:
            st.info("No rollback operations recorded.")
        else:
            for from_version, to_version in reversed(rollback_history):
                st.write(f"{from_version} -> {to_version}")

    st.markdown("#### Deployment history")
    if not deployed_versions:
        st.info("Deployment history will appear after the first successful run.")
        return

    for version in reversed(deployed_versions):
        with st.container(border=True):
            title_column, status_column = st.columns([3, 1])
            with title_column:
                st.write(f"`{version['version_tag']}` from `{version['build_id']}`")
                st.caption(
                    f"Commit: `{version['commit_hash'] or 'HEAD'}` | "
                    f"Deployed at {format_timestamp(version['deployed_at'])}"
                )
            with status_column:
                st.markdown(
                    build_status_badge(version["status"]),
                    unsafe_allow_html=True,
                )
