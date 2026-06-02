import streamlit as st
import pandas as pd
import plotly.express as px
import os

from src.preprocessing import load_logs, load_logs_from_upload, clean_logs
from src.feature_extraction import extract_user_features
from src.rule_detection import flag_suspicious_activities

SAMPLE_PATH = os.path.join(os.path.dirname(__file__), "data", "sample_logs.csv")

st.set_page_config(
    page_title="Insider Threat Detection System",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("Insider Threat Detection System")
st.markdown("**Prototype** — Rule-based log analysis & suspicious activity flagging")

uploader_key = st.session_state.get("uploader_key", 0)

with st.sidebar:
    st.header("Data Source")
    uploaded_file = st.file_uploader("Upload CSV log file", type=["csv"], key=uploader_key)
    if st.button("Load Sample Logs", type="primary"):
        if os.path.exists(SAMPLE_PATH):
            df = clean_logs(load_logs(SAMPLE_PATH))
            st.session_state["df"] = df
            st.session_state["features"] = extract_user_features(df)
            st.session_state["flags"] = flag_suspicious_activities(df)
            st.session_state["data_loaded"] = True
            st.session_state["data_source"] = "sample"
            st.session_state["uploader_key"] = uploader_key + 1
            st.rerun()
    if st.button("Clear Data"):
        for key in ["df", "features", "flags", "data_loaded", "data_source"]:
            st.session_state.pop(key, None)
        st.session_state["uploader_key"] = uploader_key + 1
        st.rerun()

data_loaded = st.session_state.get("data_loaded", False)

if uploaded_file is not None:
    raw = load_logs_from_upload(uploaded_file)
    df = clean_logs(raw)
    st.session_state["df"] = df
    st.session_state["features"] = extract_user_features(df)
    st.session_state["flags"] = flag_suspicious_activities(df)
    st.session_state["data_loaded"] = True
    st.session_state["data_source"] = "upload"
elif not data_loaded and st.session_state.get("data_source") == "sample" and os.path.exists(SAMPLE_PATH):
    df = clean_logs(load_logs(SAMPLE_PATH))
    st.session_state["df"] = df
    st.session_state["features"] = extract_user_features(df)
    st.session_state["flags"] = flag_suspicious_activities(df)
    st.session_state["data_loaded"] = True

if not st.session_state.get("data_loaded"):
    st.info("No data loaded. Upload a CSV file or click **Load Sample Logs** in the sidebar.")
    st.stop()

df = st.session_state["df"]
features = st.session_state["features"]
flags = st.session_state["flags"]

total_users = df["user_id"].nunique()
total_logs = len(df)
total_failed_logins = int(df["failed_login_count"].sum())
total_suspicious = len(flags)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Users", total_users)
col2.metric("Total Log Entries", total_logs)
col3.metric("Failed Login Attempts", total_failed_logins)
col4.metric("Suspicious Activities Flagged", total_suspicious)

tab1, tab2, tab3, tab4 = st.tabs(
    ["Raw Logs", "User Activity Summary", "Suspicious Activity Flags", "Charts"]
)

with tab1:
    st.subheader("Imported Log Data")
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.caption(f"Showing {len(df)} log entries")

with tab2:
    st.subheader("User Activity Summary")
    cols = [
        "user_id", "total_login_count", "failed_login_count",
        "average_session_duration", "total_file_access_count",
        "total_data_transfer_mb", "unusual_login_time_count", "total_events"
    ]
    display_cols = [c for c in cols if c in features.columns]
    st.dataframe(features[display_cols], use_container_width=True, hide_index=True)
    st.caption(f"Showing {len(features)} users")

with tab3:
    st.subheader("Suspicious Activity Flags")
    if not flags.empty:
        st.dataframe(flags, use_container_width=True, hide_index=True)
        st.caption(f"Total flagged: {len(flags)}")

        risk_counts = flags["risk_level"].value_counts().reindex(
            ["Low", "Medium", "High"], fill_value=0
        )
        rc1, rc2, rc3 = st.columns(3)
        rc1.metric("High Risk", risk_counts.get("High", 0))
        rc2.metric("Medium Risk", risk_counts.get("Medium", 0))
        rc3.metric("Low Risk", risk_counts.get("Low", 0))
    else:
        st.success("No suspicious activities detected based on current rules.")

with tab4:
    st.subheader("Visualizations")

    if not flags.empty:
        sus_by_user = flags.groupby("user_id").size().reset_index(name="count")
        fig1 = px.bar(
            sus_by_user, x="user_id", y="count",
            title="Suspicious Activities by User",
            labels={"user_id": "User ID", "count": "Flag Count"},
            color="count", color_continuous_scale="Reds",
        )
        st.plotly_chart(fig1, use_container_width=True)
    else:
        st.info("No suspicious activities to chart.")

    failed_by_user = features[features["failed_login_count"] > 0][
        ["user_id", "failed_login_count"]
    ].sort_values("failed_login_count", ascending=False)

    if not failed_by_user.empty:
        fig2 = px.bar(
            failed_by_user, x="user_id", y="failed_login_count",
            title="Failed Login Count by User",
            labels={"user_id": "User ID", "failed_login_count": "Failed Logins"},
            color="failed_login_count", color_continuous_scale="Oranges",
        )
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("No failed logins to chart.")

st.markdown("---")
st.caption("Insider Threat Detection System | Built with Streamlit &amp; Pandas")
