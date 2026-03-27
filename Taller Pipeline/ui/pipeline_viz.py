"""
Pipeline visualization UI components for Streamlit.
"""

from __future__ import annotations

import streamlit as st

from pipeline.simulator import PipelineSimulator
from ui.common import build_status_badge, format_status, format_timestamp


def render_pipeline_stages(simulator: PipelineSimulator) -> None:
    """
    Render the ordered linked-list pipeline stages.

    Args:
        simulator: Pipeline simulator instance.
    """
    st.subheader("Pipeline Flow")
    st.caption(
        "Execution order: Checkout -> Install -> Lint -> Test -> Deploy. "
        "The stage view reflects the most recent processed build."
    )

    stages = simulator.get_pipeline_stages()
    if not stages:
        st.warning("No pipeline stages are available.")
        return

    columns = st.columns(len(stages))
    for index, (column, stage) in enumerate(zip(columns, stages), start=1):
        with column:
            with st.container(border=True):
                st.caption(f"Stage {index}")
                st.markdown(f"**{stage['name']}**")
                st.markdown(
                    build_status_badge(stage["status"]),
                    unsafe_allow_html=True,
                )
                st.write(stage["description"])
                st.write(f"Last duration: {stage['duration']:.2f}s")
                st.write(f"Expected duration: {stage['expected_duration']:.2f}s")


def render_pipeline_details(simulator: PipelineSimulator) -> None:
    """
    Render detailed metrics for every pipeline stage.

    Args:
        simulator: Pipeline simulator instance.
    """
    st.subheader("Pipeline Stage Details")

    stages = simulator.get_pipeline_stages()
    if not stages:
        st.warning("No pipeline stages are available.")
        return

    tabs = st.tabs([stage["name"] for stage in stages])
    for tab, stage in zip(tabs, stages):
        with tab:
            summary_columns = st.columns(4)
            summary_columns[0].metric("Status", format_status(stage["status"]))
            summary_columns[1].metric("Last duration", f"{stage['duration']:.2f}s")
            summary_columns[2].metric(
                "Expected duration",
                f"{stage['expected_duration']:.2f}s",
            )
            summary_columns[3].metric(
                "Failure rate",
                f"{stage['failure_rate'] * 100:.0f}%",
            )

            st.markdown(
                build_status_badge(stage["status"]),
                unsafe_allow_html=True,
            )
            st.write(stage["description"])

            progress_map = {
                "pending": 0.0,
                "running": 0.5,
                "success": 1.0,
                "failed": 1.0,
                "skipped": 0.25,
            }
            st.progress(progress_map.get(stage["status"], 0.0))

            time_columns = st.columns(2)
            time_columns[0].write(
                f"Start time: {format_timestamp(stage['start_time'], 'Not started')}"
            )
            time_columns[1].write(
                f"End time: {format_timestamp(stage['end_time'], 'Not finished')}"
            )

            if stage["error_message"]:
                st.error(stage["error_message"])
            else:
                st.success("No error recorded for this stage.")

            st.caption(f"Generated log entries: {stage['log_count']}")


def render_stage_comparison(stages_data: list[dict]) -> None:
    """
    Render aggregate stage performance metrics and a simple chart.

    Args:
        stages_data: Pipeline stage snapshots.
    """
    st.subheader("Stage Performance")
    if not stages_data:
        st.warning("No stage performance data is available.")
        return

    total_duration = sum(stage["duration"] for stage in stages_data)
    successful_stages = sum(1 for stage in stages_data if stage["status"] == "success")

    metrics = st.columns(3)
    metrics[0].metric("Total duration", f"{total_duration:.2f}s")
    metrics[1].metric(
        "Average stage duration",
        f"{(total_duration / len(stages_data)):.2f}s",
    )
    metrics[2].metric(
        "Successful stages",
        f"{successful_stages}/{len(stages_data)}",
    )

    st.caption("Latest stage durations")
    chart_data = {
        "stage": [stage["name"] for stage in stages_data],
        "duration": [stage["duration"] for stage in stages_data],
    }

    try:
        import pandas as pd

        dataframe = pd.DataFrame(chart_data)
        st.bar_chart(dataframe.set_index("stage"), use_container_width=True)
    except ImportError:
        st.info("Install pandas to display the stage duration chart.")
