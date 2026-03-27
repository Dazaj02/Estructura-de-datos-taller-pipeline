"""
Main Streamlit application for the CI/CD Pipeline Simulator.
"""

from __future__ import annotations

import json

import streamlit as st

from pipeline.simulator import PipelineSimulator
from ui.common import build_status_badge, format_timestamp
from ui.dashboard import (
    render_agent_dashboard,
    render_job_queue,
    render_job_statistics,
    render_production_versions,
)
from ui.log_console import render_log_console, render_log_export
from ui.pipeline_viz import (
    render_pipeline_details,
    render_pipeline_stages,
    render_stage_comparison,
)


st.set_page_config(
    page_title="CI/CD Pipeline Simulator",
    layout="wide",
    initial_sidebar_state="expanded",
)


def apply_app_styles() -> None:
    """Apply the custom dashboard styling."""
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(circle at top right, rgba(45, 91, 173, 0.08), transparent 28%),
                linear-gradient(180deg, #f4f7fb 0%, #eef2f7 100%);
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        .hero-card {
            background: linear-gradient(135deg, #102542 0%, #203a5b 55%, #2d5bad 100%);
            color: #ffffff;
            border-radius: 24px;
            padding: 2rem 2.2rem;
            box-shadow: 0 18px 48px rgba(16, 37, 66, 0.18);
            margin-bottom: 1.5rem;
        }

        .hero-card h1 {
            margin: 0 0 0.6rem 0;
            font-size: 2.4rem;
            font-family: "Trebuchet MS", "Segoe UI", sans-serif;
        }

        .hero-card p {
            margin: 0;
            max-width: 48rem;
            line-height: 1.55;
            color: rgba(255, 255, 255, 0.88);
        }

        .hero-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.9rem;
            margin-top: 1.35rem;
        }

        .hero-metric {
            background: rgba(255, 255, 255, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.16);
            border-radius: 18px;
            padding: 0.9rem 1rem;
        }

        .hero-metric span {
            display: block;
            font-size: 0.82rem;
            color: rgba(255, 255, 255, 0.74);
        }

        .hero-metric strong {
            display: block;
            margin-top: 0.25rem;
            font-size: 1.25rem;
        }

        .section-note {
            color: #4d5b6b;
            margin-top: -0.4rem;
            margin-bottom: 0.8rem;
        }

        .job-card {
            background: rgba(255, 255, 255, 0.75);
            border: 1px solid rgba(82, 96, 118, 0.15);
            border-radius: 18px;
            padding: 1rem 1.1rem;
            margin-bottom: 0.75rem;
        }

        .job-card h4 {
            margin: 0 0 0.35rem 0;
        }

        @media (max-width: 900px) {
            .hero-grid {
                grid-template-columns: 1fr 1fr;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def initialize_session_state() -> None:
    """Initialize Streamlit session state values."""
    if "simulator" not in st.session_state:
        st.session_state.simulator = PipelineSimulator()
    if "notice_message" not in st.session_state:
        st.session_state.notice_message = ""
    if "notice_level" not in st.session_state:
        st.session_state.notice_level = "info"


def set_notice(message: str, level: str = "info") -> None:
    """
    Store a transient UI notice.

    Args:
        message: Message to display.
        level: Streamlit feedback level.
    """
    st.session_state.notice_message = message
    st.session_state.notice_level = level


def render_notice() -> None:
    """Render and clear the latest stored UI notice."""
    message = st.session_state.get("notice_message", "")
    if not message:
        return

    level = st.session_state.get("notice_level", "info")
    renderer = {
        "success": st.success,
        "warning": st.warning,
        "error": st.error,
        "info": st.info,
    }.get(level, st.info)
    renderer(message)
    st.session_state.notice_message = ""


def render_header(simulator: PipelineSimulator) -> None:
    """
    Render the hero section at the top of the dashboard.

    Args:
        simulator: Pipeline simulator instance.
    """
    stats = simulator.get_statistics()
    current_version = simulator.get_current_version()
    active_version = current_version["version_tag"] if current_version else "Not deployed"

    st.markdown(
        f"""
        <section class="hero-card">
            <p style="letter-spacing:0.08em;font-size:0.78rem;font-weight:700;margin-bottom:0.6rem;">
                PIPELINE CONTROL ROOM
            </p>
            <h1>CI/CD Pipeline Simulator</h1>
            <p>
                Explore a clean, modular simulation of build orchestration with
                execution agents, FIFO job scheduling, linked pipeline stages,
                LIFO rollback history, and a searchable real-time log console.
            </p>
            <div class="hero-grid">
                <div class="hero-metric">
                    <span>Submitted jobs</span>
                    <strong>{stats['submitted_jobs']}</strong>
                </div>
                <div class="hero-metric">
                    <span>Queued jobs</span>
                    <strong>{stats['queued_jobs']}</strong>
                </div>
                <div class="hero-metric">
                    <span>Success rate</span>
                    <strong>{stats['success_rate']:.1f}%</strong>
                </div>
                <div class="hero-metric">
                    <span>Active version</span>
                    <strong>{active_version}</strong>
                </div>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar(simulator: PipelineSimulator) -> None:
    """
    Render the sidebar control center.

    Args:
        simulator: Pipeline simulator instance.
    """
    with st.sidebar:
        st.title("Control Center")
        st.caption("Queue builds, run execution batches, and manage production state.")

        with st.form("job_submission_form"):
            st.subheader("Queue a Build Job")
            project_name = st.text_input(
                "Project name",
                value="web-portal",
                placeholder="Example: payments-api",
            )
            branch = st.text_input(
                "Branch",
                value="main",
                placeholder="Example: release/2026.03",
            )
            commit_hash = st.text_input(
                "Commit hash",
                value="abc123def456",
                placeholder="Optional commit reference",
            )
            submitted = st.form_submit_button(
                "Add job to queue",
                use_container_width=True,
            )

        if submitted:
            normalized_name = project_name.strip()
            if not normalized_name:
                set_notice("Project name is required before queuing a job.", "error")
            else:
                job_id = simulator.submit_job(
                    project_name=normalized_name,
                    branch=branch.strip() or "main",
                    commit_hash=commit_hash.strip(),
                )
                set_notice(f"Queued build job {job_id}.", "success")

        st.divider()
        st.subheader("Run the Simulation")

        if st.button("Process next batch", use_container_width=True):
            processed_jobs = simulator.assign_jobs_to_agents()
            if processed_jobs > 0:
                set_notice(f"Processed {processed_jobs} queued job(s).", "success")
            else:
                set_notice("No jobs were processed because the queue is empty.", "info")

        if st.button("Emergency rollback", use_container_width=True):
            version_tag = simulator.emergency_rollback()
            if version_tag:
                set_notice(f"Rolled production back to {version_tag}.", "warning")
            else:
                set_notice(
                    "Rollback is unavailable until at least two versions exist.",
                    "error",
                )

        if st.button("Reset simulator", use_container_width=True):
            simulator.reset_simulator()
            set_notice("Simulator state has been reset.", "info")

        st.divider()
        st.subheader("Quick Metrics")
        stats = simulator.get_statistics()
        quick_left, quick_right = st.columns(2)
        quick_left.metric("Agents", stats["total_agents"])
        quick_left.metric("Queued", stats["queued_jobs"])
        quick_right.metric("Completed", stats["completed_jobs"])
        quick_right.metric("Versions", stats["deployed_versions"])


def render_overview_metrics(simulator: PipelineSimulator) -> None:
    """
    Render the summary metrics row below the hero section.

    Args:
        simulator: Pipeline simulator instance.
    """
    stats = simulator.get_statistics()
    current_version = simulator.get_current_version()
    current_version_label = (
        current_version["version_tag"] if current_version else "Not deployed"
    )

    metric_columns = st.columns(5)
    metric_columns[0].metric("Submitted jobs", stats["submitted_jobs"])
    metric_columns[1].metric("Processed jobs", stats["processed_jobs"])
    metric_columns[2].metric("Available agents", stats["available_agents"])
    metric_columns[3].metric("Rollbacks", stats["rollback_count"])
    metric_columns[4].metric("Active version", current_version_label)


def render_jobs_tab(simulator: PipelineSimulator) -> None:
    """
    Render the detailed jobs workspace.

    Args:
        simulator: Pipeline simulator instance.
    """
    st.subheader("Job Workspace")
    st.caption(
        "Inspect queued, successful, and failed jobs without switching away from the main dashboard."
    )

    queued_jobs = simulator.get_queued_jobs()
    completed_jobs = simulator.get_completed_jobs()
    failed_jobs = simulator.get_failed_jobs()

    view = st.radio(
        "Show",
        ["Queue", "Completed", "Failed", "All"],
        horizontal=True,
    )

    if view in {"Queue", "All"}:
        st.markdown("#### Queued jobs")
        if not queued_jobs:
            st.info("No jobs are waiting in the queue.")
        for position, job in enumerate(queued_jobs, start=1):
            st.markdown(
                f"""
                <div class="job-card">
                    <h4>#{position} {job.project_name}</h4>
                    <div>Job ID: <code>{job.job_id}</code></div>
                    <div>Branch: <code>{job.branch}</code></div>
                    <div>Commit: <code>{job.commit_hash or 'HEAD'}</code></div>
                    <div>Queued at: {job.created_at.strftime("%Y-%m-%d %H:%M:%S")}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    if view in {"Completed", "All"}:
        st.markdown("#### Completed jobs")
        if not completed_jobs:
            st.info("No completed jobs yet.")
        for job in reversed(completed_jobs[-8:]):
            with st.expander(f"{job['project_name']} ({job['job_id']})", expanded=False):
                st.markdown(build_status_badge(job["status"]), unsafe_allow_html=True)
                st.write(f"Agent: `{job['assigned_agent']}`")
                st.write(f"Duration: {job['duration']:.2f}s")
                st.write(f"Started: {format_timestamp(job['started_at'])}")
                st.write(f"Completed: {format_timestamp(job['completed_at'])}")
                st.write(f"Commit: `{job['commit_hash'] or 'HEAD'}`")
                st.caption("Stage results")
                for stage_name, completed in job["stages_completed"].items():
                    marker = "[x]" if completed else "[ ]"
                    st.write(f"{marker} {stage_name}")

    if view in {"Failed", "All"}:
        st.markdown("#### Failed jobs")
        if not failed_jobs:
            st.info("No failed jobs yet.")
        for job in reversed(failed_jobs[-8:]):
            with st.expander(f"{job['project_name']} ({job['job_id']})", expanded=False):
                st.markdown(build_status_badge(job["status"]), unsafe_allow_html=True)
                st.write(f"Agent: `{job['assigned_agent']}`")
                st.write(f"Started: {format_timestamp(job['started_at'])}")
                st.write(f"Completed: {format_timestamp(job['completed_at'])}")
                st.write(f"Commit: `{job['commit_hash'] or 'HEAD'}`")
                st.error(job["error_message"] or "No detailed failure message was recorded.")


def render_export_tab(simulator: PipelineSimulator) -> None:
    """
    Render the export workspace.

    Args:
        simulator: Pipeline simulator instance.
    """
    render_log_export(simulator)
    st.divider()
    st.subheader("Export Simulator Data")
    st.caption("Download the current simulator state for reports, demos, or debugging.")

    queue_export = [job.get_info() for job in simulator.get_queued_jobs()]
    snapshot = {
        "statistics": simulator.get_statistics(),
        "queue": queue_export,
        "completed_jobs": simulator.get_completed_jobs(),
        "failed_jobs": simulator.get_failed_jobs(),
        "pipeline_stages": simulator.get_pipeline_stages(),
        "versions": simulator.get_deployed_versions(),
        "rollback_history": simulator.get_rollback_history(),
    }

    export_columns = st.columns(3)
    export_columns[0].download_button(
        label="Download agent status",
        data=json.dumps(simulator.get_agent_status(), indent=2),
        file_name="agent_status.json",
        mime="application/json",
        use_container_width=True,
    )
    export_columns[1].download_button(
        label="Download pipeline stages",
        data=json.dumps(simulator.get_pipeline_stages(), indent=2),
        file_name="pipeline_stages.json",
        mime="application/json",
        use_container_width=True,
    )
    export_columns[2].download_button(
        label="Download full snapshot",
        data=json.dumps(snapshot, indent=2),
        file_name="simulator_snapshot.json",
        mime="application/json",
        use_container_width=True,
    )


def main() -> None:
    """Main Streamlit entry point."""
    initialize_session_state()
    apply_app_styles()

    simulator: PipelineSimulator = st.session_state.simulator

    render_sidebar(simulator)
    render_header(simulator)
    render_notice()
    render_overview_metrics(simulator)

    overview_tab, jobs_tab, pipeline_tab, logs_tab, export_tab = st.tabs(
        ["Overview", "Jobs", "Pipeline", "Logs", "Export"]
    )

    with overview_tab:
        left_column, right_column = st.columns([1.2, 1])
        with left_column:
            render_agent_dashboard(simulator)
        with right_column:
            render_job_queue(simulator)

        st.divider()
        render_job_statistics(simulator)

        st.divider()
        render_production_versions(simulator)

    with jobs_tab:
        render_jobs_tab(simulator)

    with pipeline_tab:
        render_pipeline_stages(simulator)
        st.divider()
        render_pipeline_details(simulator)
        st.divider()
        render_stage_comparison(simulator.get_pipeline_stages())

    with logs_tab:
        render_log_console(simulator)

    with export_tab:
        render_export_tab(simulator)

    st.divider()
    footer_columns = st.columns(3)
    footer_columns[0].caption("Architecture: Python backend with modular Streamlit UI")
    footer_columns[1].caption(
        "Data structures: Array, Queue, Stack, Singly Linked List, Native Lists"
    )
    footer_columns[2].caption("Focus: clean code, traceable state, and simulation clarity")


if __name__ == "__main__":
    main()
