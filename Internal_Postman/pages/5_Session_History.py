import streamlit as st
import pandas as pd
import json

st.set_page_config(page_title="Session History", layout="wide")

st.header("Session Activity Log")
st.write("View API calls executed during your current browser session. This log clears upon application refresh.")
st.markdown("---")

if "session_log" not in st.session_state or not st.session_state["session_log"]:
    st.info("No API calls have been made in this session yet.")
else:
    # Action Row (Export and Clear actions)
    col_csv, col_json, col_space, col_clear = st.columns([1.5, 1.5, 6, 1.5])
    
    df = pd.DataFrame(st.session_state["session_log"])
    csv_data = df.to_csv(index=False).encode('utf-8')
    json_data = json.dumps(st.session_state["session_log"], indent=4)
    
    with col_csv:
        st.download_button("Download CSV", data=csv_data, file_name="session_log.csv", mime="text/csv", use_container_width=True)
    with col_json:
        st.download_button("Download JSON", data=json_data, file_name="session_log.json", mime="application/json", use_container_width=True)
    with col_clear:
        if st.button("Clear Log", type="primary", use_container_width=True):
            st.session_state["session_log"] = []
            st.rerun()

    # Summary Table
    summary_df = df[["Time", "Region", "Flow", "Action", "Status"]]
    st.dataframe(summary_df, hide_index=True, use_container_width=True)
    
    st.markdown("### Execution Details")
    for log in reversed(st.session_state["session_log"]):
        status_color = "🟢" if str(log["Status"]).startswith("2") else "🔴"
        with st.expander(f"{status_color} {log['Time']} | {log['Region']} - {log['Action']} (Status: {log['Status']})"):
            st.code(log['cURL'], language="bash")
