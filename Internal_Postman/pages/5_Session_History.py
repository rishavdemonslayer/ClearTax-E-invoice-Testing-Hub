import streamlit as st
import pandas as pd
import json

st.set_page_config(page_title="Session History", layout="wide")

st.header("Session Activity Log")
st.write("Select specific API calls to export using the checkboxes. Click the 'Export' column header to select all logs.")
st.markdown("---")

if "session_log" not in st.session_state or not st.session_state["session_log"]:
    st.info("No API calls have been made in this session yet.")
else:
    col_empty, col_clear = st.columns([8, 1])
    with col_clear:
        if st.button("Clear Log", type="primary", use_container_width=True):
            st.session_state["session_log"] = []
            st.rerun()

    df = pd.DataFrame(st.session_state["session_log"])
    df = df.iloc[::-1].reset_index(drop=True)
    df.insert(0, "Export", False)
    
    st.markdown("### Select Logs for Export")
    
    edited_df = st.data_editor(
        df,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Export": st.column_config.CheckboxColumn("Export", help="Select to export this log", default=False),
            "cURL": None 
        },
        disabled=["Time", "Region", "Flow", "Action", "Status"]
    )

    selected_rows = edited_df[edited_df["Export"]]
    
    if not selected_rows.empty:
        export_df = selected_rows.drop(columns=["Export"])
        export_dict = export_df.to_dict("records")
        
        csv_data = export_df.to_csv(index=False).encode('utf-8')
        json_data = json.dumps(export_dict, indent=4)
        
        st.markdown("### Download Options")
        col_csv, col_json, _ = st.columns([2, 2, 6])
        
        with col_csv:
            st.download_button(
                label=f"Download {len(export_df)} Logs (CSV)", 
                data=csv_data, 
                file_name="selected_session_logs.csv", 
                mime="text/csv", 
                use_container_width=True
            )
        with col_json:
            st.download_button(
                label=f"Download {len(export_df)} Logs (JSON)", 
                data=json_data, 
                file_name="selected_session_logs.json", 
                mime="application/json", 
                use_container_width=True
            )

    st.markdown("---")
    st.markdown("### Execution Details")
    for log in reversed(st.session_state["session_log"]):
        status_indicator = "SUCCESS" if str(log["Status"]).startswith("2") else "ERROR"
        with st.expander(f"[{status_indicator}] {log['Time']} | {log['Region']} - {log['Action']} (Status: {log['Status']})"):
            st.code(log['cURL'], language="bash")
