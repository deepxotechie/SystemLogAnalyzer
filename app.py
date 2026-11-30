
import streamlit as st
import pandas as pd
import plotly.express as px
import re

st.set_page_config(
    page_title="System Log Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 System Log Analyzer")
st.caption("Analyze system logs, detect errors and monitor events.")

sample_logs = """2026-11-30 08:00:01 INFO System started successfully
2026-11-30 08:01:10 WARNING Memory usage above 75 percent
2026-11-30 08:02:15 ERROR Database connection failed
2026-11-30 08:03:20 INFO User logged in
2026-11-30 08:04:25 CRITICAL Server disk space exhausted
2026-11-30 08:05:30 INFO Backup completed
2026-11-30 08:06:35 ERROR API request failed
2026-11-30 08:07:40 WARNING CPU usage above threshold
2026-11-30 08:08:45 INFO Service restarted
2026-11-30 08:09:50 ERROR Authentication failure
2026-11-30 08:10:55 INFO Configuration updated
2026-11-30 08:11:10 WARNING Network latency detected
2026-11-30 08:12:15 ERROR File access denied
2026-11-30 08:13:20 INFO System check completed
2026-11-30 08:14:25 CRITICAL System process crashed
2026-11-30 08:15:30 INFO New session created
2026-11-30 08:16:35 ERROR Timeout occurred
2026-11-30 08:17:40 WARNING Storage usage above 80 percent
2026-11-30 08:18:45 INFO Scheduled task completed
2026-11-30 08:19:50 ERROR Server response failed
"""

uploaded_file = st.file_uploader(
    "Upload a log file",
    type=["log", "txt"]
)

if uploaded_file:
    log_text = uploaded_file.read().decode(
        "utf-8", errors="replace"
    )
else:
    log_text = sample_logs
    st.info("Using sample logs. Upload your own file to analyze it.")

log_lines = log_text.splitlines()

data = []

for line in log_lines:
    match = re.match(
        r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+(INFO|WARNING|ERROR|CRITICAL)\s+(.*)",
        line
    )

    if match:
        timestamp, level, message = match.groups()

        data.append({
            "Timestamp": timestamp,
            "Level": level,
            "Message": message
        })
    elif line.strip():
        data.append({
            "Timestamp": "Unknown",
            "Level": "OTHER",
            "Message": line
        })

df = pd.DataFrame(data)

if not df.empty:

    st.subheader("Log Summary")

    total = len(df)
    errors = df["Level"].isin(["ERROR", "CRITICAL"]).sum()
    warnings = (df["Level"] == "WARNING").sum()
    info_count = (df["Level"] == "INFO").sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Events", total)
    c2.metric("Errors & Critical", int(errors))
    c3.metric("Warnings", int(warnings))
    c4.metric("Info Events", int(info_count))

    st.divider()

    st.subheader("Log Severity Distribution")

    counts = df["Level"].value_counts().reset_index()
    counts.columns = ["Level", "Count"]

    fig = px.pie(
        counts,
        names="Level",
        values="Count",
        hole=0.4,
        title="Event Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Event Frequency")

    bar = px.bar(
        counts,
        x="Level",
        y="Count",
        color="Level",
        title="Number of Events by Severity"
    )

    st.plotly_chart(bar, use_container_width=True)

    st.subheader("Filter Logs")

    levels = sorted(df["Level"].unique())

    selected_levels = st.multiselect(
        "Select severity levels",
        levels,
        default=levels
    )

    filtered_df = df[df["Level"].isin(selected_levels)]

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    st.subheader("Critical Error Analysis")

    critical_df = df[df["Level"] == "CRITICAL"]
    error_df = df[df["Level"] == "ERROR"]

    if len(critical_df) > 0:
        st.error("Critical events detected!")
        st.dataframe(critical_df, use_container_width=True)
    else:
        st.success("No critical events detected.")

    if len(error_df) > 0:
        st.warning("Errors detected in the system.")
        st.dataframe(error_df, use_container_width=True)

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download filtered logs as CSV",
        data=csv,
        file_name="filtered_logs.csv",
        mime="text/csv"
    )

else:
    st.warning("No logs available for analysis.")

st.sidebar.title("About")
st.sidebar.write(
    "This application analyzes system logs, "
    "categorizes severity levels and visualizes "
    "system events."
)

st.sidebar.write("Built with Python, Streamlit and Pandas.")
