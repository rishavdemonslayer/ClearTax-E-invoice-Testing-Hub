import streamlit as st
import pandas as pd

st.set_page_config(page_title="Session History", layout="wide")

st.header("Session Activity Log")
st.write("View the API calls executed during your current browser session. This log will clear when the application is refreshed.")
st.markdown("---")

if "session_log" not in st.session_state or not st.session_state["session_log"]:
    st.info("No API calls have been made in this session yet.")
else:
    col1, col2 = st.columns([8, 1])
    with col2:
        if st.button("Clear Log", type="primary", use_container_width=True):
            st.session_state["session_log"] = []
            st.rerun()

    # Display high-level summary table
    df = pd.DataFrame(st.session_state["session_log"])
    summary_df = df[["Time", "Region", "Flow", "Action", "Status"]]
    st.dataframe(summary_df, hide_index=True, use_container_width=True)
    
    st.markdown("### Execution Details")
    # Display detailed expanders for each log entry (newest first)
    for log in reversed(st.session_state["session_log"]):
        status_color = "🟢" if str(log["Status"]).startswith("2") else "🔴"
        
        with st.expander(f"{status_color} {log['Time']} | {log['Region']} - {log['Action']} (Status: {log['Status']})"):
            st.code(log['cURL'], language="bash")
