"""
Log console UI components for Streamlit.
"""

from __future__ import annotations

import json

import streamlit as st

from pipeline.simulator import PipelineSimulator


def render_log_console(simulator: PipelineSimulator) -> None:
    """
    Render the log console with filtering and search controls.

    Args:
        simulator: Pipeline simulator instance.
    """
    st.subheader("Log Console")
    st.caption("Native Python lists power the filtered and searchable activity feed.")

    log_viewer = simulator.log_viewer
    stats = log_viewer.get_statistics()
    all_logs = log_viewer.get_all_logs()

    summary_columns = st.columns(4)
    summary_columns[0].metric("Total logs", stats["total_logs"])
    summary_columns[1].metric("Errors", stats["by_level"].get("ERROR", 0))
    summary_columns[2].metric("Warnings", stats["by_level"].get("WARNING", 0))
    summary_columns[3].metric("Success", stats["by_level"].get("SUCCESS", 0))

    filter_columns = st.columns(3)
    with filter_columns[0]:
        search_query = st.text_input(
            "Search message text",
            placeholder="Type a keyword or job id",
        )
    with filter_columns[1]:
        selected_levels = st.multiselect(
            "Levels",
            options=["INFO", "WARNING", "ERROR", "DEBUG", "SUCCESS"],
            default=["INFO", "WARNING", "ERROR", "SUCCESS"],
        )
    with filter_columns[2]:
        selected_sources = st.multiselect(
            "Sources",
            options=sorted(stats["by_source"].keys()),
        )

    display_columns = st.columns(3)
    with display_columns[0]:
        log_limit = st.slider("Rows to display", min_value=10, max_value=300, value=80)
    with display_columns[1]:
        newest_first = st.checkbox("Newest first", value=True)
    with display_columns[2]:
        log_format = st.radio("View mode", ["Formatted", "Raw"], horizontal=True)

    filtered_logs = all_logs
    if search_query:
        query = search_query.lower()
        filtered_logs = [
            log
            for log in filtered_logs
            if query in log.message.lower() or query in log.job_id.lower()
        ]
    if selected_levels:
        filtered_logs = [
            log for log in filtered_logs if log.level.value in selected_levels
        ]
    if selected_sources:
        filtered_logs = [log for log in filtered_logs if log.source in selected_sources]

    st.info(f"Showing {len(filtered_logs)} of {len(all_logs)} log entries.")

    logs_to_display = filtered_logs[-log_limit:]
    if newest_first:
        logs_to_display = list(reversed(logs_to_display))

    if not logs_to_display:
        st.warning("No log entries match the current filters.")
    else:
        with st.container(border=True):
            for log in logs_to_display:
                timestamp = log.timestamp.strftime("%H:%M:%S")
                header = (
                    f"`{timestamp}` **{log.level.value}** "
                    f"`{log.source}`"
                )
                if log.job_id:
                    header += f" `job:{log.job_id}`"

                if log_format == "Formatted":
                    st.markdown(header)
                    st.write(log.message)
                    st.divider()
                else:
                    st.code(str(log), language="text")

    stat_columns = st.columns(2)
    with stat_columns[0]:
        st.markdown("#### Logs by level")
        if not stats["by_level"]:
            st.caption("No log levels recorded yet.")
        for level, count in stats["by_level"].items():
            st.write(f"- {level}: {count}")

    with stat_columns[1]:
        st.markdown("#### Logs by source")
        if not stats["by_source"]:
            st.caption("No log sources recorded yet.")
        for source, count in stats["by_source"].items():
            st.write(f"- {source}: {count}")


def render_log_export(simulator: PipelineSimulator) -> None:
    """
    Render direct log export controls.

    Args:
        simulator: Pipeline simulator instance.
    """
    st.subheader("Export Logs")
    st.caption("Download the current log history as plain text or JSON.")

    log_viewer = simulator.log_viewer
    export_columns = st.columns(2)

    with export_columns[0]:
        st.download_button(
            label="Download logs as TXT",
            data=log_viewer.export_logs_as_text(),
            file_name="pipeline_logs.txt",
            mime="text/plain",
            use_container_width=True,
        )

    with export_columns[1]:
        st.download_button(
            label="Download logs as JSON",
            data=json.dumps(log_viewer.export_logs_as_json(), indent=2),
            file_name="pipeline_logs.json",
            mime="application/json",
            use_container_width=True,
        )
