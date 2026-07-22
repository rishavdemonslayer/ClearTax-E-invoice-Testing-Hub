import streamlit as st
import pandas as pd
import json
import requests
import re
from utils.helpers import log_activity, generate_curl

st.set_page_config(page_title="Session History", layout="wide")

# Extract request components from cURL string.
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
    curl_cmd = log_entry.get("cURL", "")
    if not curl_cmd:
        st.warning("No cURL command found for this log.")
        return

    method, url, headers, params, body_str = parse_curl_string(curl_cmd)

    # Render request method and URL.
    st.markdown(f"### **{method}** `{url}`")
    st.divider()
    
    # Render configuration tabs for body, headers, and parameters.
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
                # Parse JSON inputs into standard dictionaries.
                parsed_body = json.loads(edited_body) if edited_body.strip() else None
                parsed_headers = json.loads(edited_headers) if edited_headers.strip() else {}
                parsed_params = json.loads(edited_params) if edited_params.strip() else {}

                # Execute API call.
                response = requests.request(
                    method=method,
                    url=url,
                    headers=parsed_headers,
                    json=parsed_body,
                    params=parsed_params,
                    timeout=15
                )
                
                # Reconstruct the full URL if parameters exist.
                full_retry_url = url
                if parsed_params:
                    qs = "&".join([f"{k}={v}" for k, v in parsed_params.items()])
                    full_retry_url = f"{url}?{qs}"
                    
                # Generate updated cURL command.
                new_curl = generate_curl(
                    method=method,
                    url=full_retry_url,
                    headers=parsed_headers,
                    payload=parsed_body
                )
                
                # Prevent duplicate retry tags in the action string.
                original_action = log_entry.get("Action", "API Call")
                clean_action = original_action.replace(" [RETRY]", "")
                
                # Log the retried request to session state.
                log_activity(
                    region=log_entry.get("Region", "Unknown"),
                    flow=log_entry.get("Flow", "Unknown"),
                    action=f"{clean_action} [RETRY]",
                    status=str(response.status_code),
                    curl_cmd=new_curl
                )
                
                # Render response status and payload.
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
    col_empty, col_clear = st.columns([8, 1])
    with col_clear:
        if st.button("Clear Log", type="primary", use_container_width=True):
            st.session_state["session_log"] = []
            st.rerun()

    st.markdown("### API Call History")
    
    logs_to_export = []
    
    # Header Row (Added centered HTML for the Export header)
    hc1, hc2, hc3, hc4, hc5 = st.columns([1.5, 2, 4, 2, 1])
    hc1.markdown("**Time**")
    hc2.markdown("**Routing**")
    hc3.markdown("**Action & Status**")
    hc4.markdown("**Replay**")
    hc5.markdown("<div style='text-align: center;'><b>Export</b></div>", unsafe_allow_html=True)
    
    #Iterate through logs and build a custom UI list
    for idx, log in enumerate(st.session_state["session_log"]):
        with st.container(border=True):
            
            #vertical_alignment="center" perfectly aligns the text with the buttons
            c1, c2, c3, c4, c5 = st.columns([1.5, 2, 4, 2, 1], vertical_alignment="center")
            
            #Time
            c1.write(f"{log['Time']}")
            
            #Region & Flow
            c2.write(f"**{log['Region']}** ➔ {log['Flow']}")
            
            #Action and Status Badge
            status = str(log['Status'])
            status_color = "green" if status.startswith("2") else "red"
            c3.markdown(f"{log['Action']} &nbsp; `:{status_color}[ {status} ]`")
            
            #The Native Button
            with c4:
                if st.button("Inspect & Replay", key=f"replay_{idx}", use_container_width=True):
                    replay_request_dialog(log)
                    
            #Export Checkbox (Nested columns force it to center align)
            with c5:
                sub_c1, sub_c2, sub_c3 = st.columns([1, 1, 1])
                with sub_c2:
                    if st.checkbox("Select", key=f"export_chk_{idx}", label_visibility="collapsed"):
                        logs_to_export.append(log)

            # Tap-to-expand cURL
            with st.expander("View Executed cURL"):
                st.code(log.get('cURL', 'No cURL available'), language="bash")

    #Export Logic
    if logs_to_export:
        st.markdown("---")
        st.markdown("### Download Options")
        
        export_df = pd.DataFrame(logs_to_export)
        if "request_details" in export_df.columns:
            export_df = export_df.drop(columns=["request_details"])
            
        export_dict = export_df.to_dict("records")
        csv_data = export_df.to_csv(index=False).encode('utf-8')
        json_data = json.dumps(export_dict, indent=4)
        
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
