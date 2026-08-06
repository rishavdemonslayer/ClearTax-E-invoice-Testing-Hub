import streamlit as st
import pandas as pd
import json
import requests
import re
from utils.helpers import log_activity, generate_curl

if not st.session_state.get("logged_in"):
    st.error("Access denied. Please log in from the main page.")
    st.stop()

st.set_page_config(page_title="Session History", layout="wide")

# Extract request components from cURL string for fallback parsing.
def parse_curl_string(curl_str):
    method_match = re.search(r"--request\s+([A-Z]+)", curl_str)
    method = method_match.group(1) if method_match else "GET"
    
    url_match = re.search(r"--request\s+[A-Z]+\s+'([^']+)'", curl_str)
    full_url = url_match.group(1) if url_match else ""
    url = full_url
    params = {}
    
    if "?" in full_url:
        url, qs = full_url.split("?", 1)
        for pair in qs.split("&"):
            if "=" in pair:
                k, v = pair.split("=", 1)
                params[k] = v
                
    headers = {}
    header_matches = re.findall(r"--header\s+'([^:]+):\s*(.*?)'", curl_str)
    for k, v in header_matches:
        headers[k] = v
        
    body_str = "{}"
    body_match = re.search(r"--data-raw\s+'(.*)'$", curl_str, re.DOTALL)
    if body_match:
        raw_body = body_match.group(1).replace("'\\''", "'")
        try:
            body_str = json.dumps(json.loads(raw_body), indent=4)
        except json.JSONDecodeError:
            body_str = raw_body
            
    return method, url, headers, params, body_str

# Define the modal dialog for replaying requests.
@st.dialog("Replay API Request", width="large")
def replay_request_dialog(log_entry):
    
    # Prioritize structured request details over regex parsing.
    req_details = log_entry.get("request_details")
    
    if req_details:
        method = req_details.get("method", "GET")
        url = req_details.get("url", "")
        headers = req_details.get("headers", {})
        params = req_details.get("params", {})
        body_json = req_details.get("json")
        body_str = json.dumps(body_json, indent=4) if body_json else "{}"
    else:
        curl_cmd = log_entry.get("cURL", "")
        if not curl_cmd:
            st.warning("No request data found for this log.")
            return
        method, url, headers, params, body_str = parse_curl_string(curl_cmd)

    # Render request method and URL.
    st.markdown(f"### **{method}** `{url}`")
    st.divider()
    
    # Render configuration tabs for payload modifications.
    tab1, tab2, tab3 = st.tabs(["Body", "Headers", "Params"])
    
    with tab1:
        edited_body = st.text_area("JSON Body", value=body_str, height=250)
        
    with tab2:
        default_headers = json.dumps(headers, indent=4) if headers else "{}"
        edited_headers = st.text_area("Headers (JSON format)", value=default_headers, height=150)
        
    with tab3:
        default_params = json.dumps(params, indent=4) if params else "{}"
        edited_params = st.text_area("Query Params (JSON format)", value=default_params, height=100)

    # Execute the modified request.
    if st.button("Send Retry Request", type="primary", use_container_width=True):
        with st.spinner("Executing..."):
            try:
                parsed_body = json.loads(edited_body) if edited_body.strip() else None
                parsed_headers = json.loads(edited_headers) if edited_headers.strip() else {}
                parsed_params = json.loads(edited_params) if edited_params.strip() else {}

                response = requests.request(
                    method=method,
                    url=url,
                    headers=parsed_headers,
                    json=parsed_body,
                    params=parsed_params,
                    timeout=15
                )
                
                full_retry_url = url
                if parsed_params:
                    qs = "&".join([f"{k}={v}" for k, v in parsed_params.items()])
                    full_retry_url = f"{url}?{qs}"
                    
                new_curl = generate_curl(
                    method=method,
                    url=full_retry_url,
                    headers=parsed_headers,
                    payload=parsed_body
                )
                
                original_action = log_entry.get("Action", "API Call")
                clean_action = original_action.replace(" [RETRY]", "")
                
                new_req_details = {
                    "method": method,
                    "url": url,
                    "headers": parsed_headers,
                    "params": parsed_params,
                    "json": parsed_body
                }
                
                # Log the retried request to session state.
                log_activity(
                    region=log_entry.get("Region", "Unknown"),
                    flow=log_entry.get("Flow", "Unknown"),
                    action=f"{clean_action} [RETRY]",
                    status=str(response.status_code),
                    curl_cmd=new_curl,
                    request_details=new_req_details
                )
                
                st.divider()
                st.markdown(f"### Response `Status: {response.status_code}`")
                
                try:
                    pretty_resp = json.dumps(response.json(), indent=4)
                    st.text_area("Response Body", value=pretty_resp, height=300, disabled=True)
                except json.JSONDecodeError:
                    st.text_area("Response Body", value=response.text, height=300, disabled=True)
                        
            except json.JSONDecodeError:
                st.error("Invalid JSON format in one of the input areas. Please check your formatting.")
            except Exception as e:
                st.error(f"Request failed: {e}")

# Render main page layout.
st.header("Session Activity Log")
st.write("Review your executed API calls, trigger a replay, or select logs to export.")
st.markdown("---")

if "session_log" not in st.session_state or not st.session_state["session_log"]:
    st.info("No API calls have been made in this session yet.")
else:
    # State management callback for toggling all checkboxes.
    def toggle_select_all():
        is_selected = st.session_state.get("select_all_chk", False)
        for i in range(len(st.session_state["session_log"])):
            st.session_state[f"export_chk_{i}"] = is_selected

    # Identify currently selected logs before rendering the UI.
    logs_to_export = []
    for idx, log in enumerate(st.session_state["session_log"]):
        if st.session_state.get(f"export_chk_{idx}", False):
            logs_to_export.append(log)

    # Render top action bar with aligned columns.
    action_col1, action_col2, action_col3, action_col4 = st.columns([5, 2, 2, 1], vertical_alignment="bottom")
    
    with action_col4:
        if st.button("Clear Log", type="primary", use_container_width=True):
            st.session_state["session_log"] = []
            st.rerun()

    # Render export controls conditionally if logs are selected.
    if logs_to_export:
        export_df = pd.DataFrame(logs_to_export)
        if "request_details" in export_df.columns:
            export_df = export_df.drop(columns=["request_details"])
            
        with action_col2:
            export_format = st.selectbox("Download as", ["CSV", "JSON"])
            
        with action_col3:
            if export_format == "CSV":
                csv_data = export_df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label=f"Download {len(logs_to_export)} Logs", 
                    data=csv_data, 
                    file_name="session_logs.csv", 
                    mime="text/csv", 
                    use_container_width=True
                )
            else:
                export_dict = export_df.to_dict("records")
                json_data = json.dumps(export_dict, indent=4)
                st.download_button(
                    label=f"Download {len(logs_to_export)} Logs", 
                    data=json_data, 
                    file_name="session_logs.json", 
                    mime="application/json", 
                    use_container_width=True
                )

    st.markdown("### API Call History")
    
    # Define standard column ratios for consistent list rendering.
    col_ratios = [1.5, 2, 4, 2, 1.5]
    
    # Render table header.
    hc1, hc2, hc3, hc4, hc5 = st.columns(col_ratios, vertical_alignment="center")
    hc1.markdown("**Time**")
    hc2.markdown("**Routing**")
    hc3.markdown("**Action & Status**")
    hc4.markdown("**Replay**")
    with hc5:
        st.checkbox("Select All", key="select_all_chk", on_change=toggle_select_all)
    
    # Iterate through logs and build custom UI rows.
    for idx, log in enumerate(st.session_state["session_log"]):
        with st.container(border=True):
            c1, c2, c3, c4, c5 = st.columns(col_ratios, vertical_alignment="center")
            
            c1.write(f"{log['Time']}")
            c2.write(f"**{log['Region']}** -> {log['Flow']}")
            
            status = str(log['Status'])
            status_color = "green" if status.startswith("2") else "red"
            c3.markdown(f"{log['Action']} &nbsp; `:{status_color}[ {status} ]`")
            
            with c4:
                if st.button("Inspect & Replay", key=f"replay_{idx}", use_container_width=True):
                    replay_request_dialog(log)
                    
            with c5:
                sub_c1, sub_c2, sub_c3 = st.columns([1, 1, 1])
                with sub_c2:
                    st.checkbox("Select", key=f"export_chk_{idx}", label_visibility="collapsed")

            with st.expander("View Executed cURL"):
                st.code(log.get('cURL', 'No cURL available'), language="bash")
