import streamlit as st
import json
from datetime import datetime

def generate_curl(method, url, headers, payload=None):
    curl_cmd = f"curl --location --request {method} '{url}' \\\n"
    for key, value in headers.items():
        curl_cmd += f"--header '{key}: {value}' \\\n"
    if payload:
        payload_str = json.dumps(payload).replace("'", "'\\''")
        curl_cmd += f"--data-raw '{payload_str}'"
    return curl_cmd.strip()

def log_activity(region, flow, action, status, curl_cmd, request_details=None):
    if "session_log" not in st.session_state:
        st.session_state["session_log"] = []
        
    st.session_state["session_log"].insert(0, {
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Region": region,
        "Flow": flow,
        "Action": action,
        "Status": status,
        "cURL": curl_cmd,
        "request_details": request_details or {}
    })
