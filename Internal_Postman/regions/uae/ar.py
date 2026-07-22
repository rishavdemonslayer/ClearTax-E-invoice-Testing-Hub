import streamlit as st
import requests
import json
import base64
import time
from utils.tracker import track_event
from utils.helpers import generate_curl, log_activity
from utils.templates import AR_TEMPLATES

# Encode JSON payload to Base64 format.
def convert_json_to_b64(data_dict):
    json_str = json.dumps(data_dict)
    return base64.b64encode(json_str.encode('utf-8')).decode('utf-8')

def render_ar_page():
    if not st.session_state.get("uae_auth_token") or not st.session_state.get("uae_trn"):
        st.warning("Please configure your UAE credentials on the Home page.")
        st.stop()

    auth_token = st.session_state["uae_auth_token"]
    trn_number = st.session_state["uae_trn"]
    branch = st.session_state["uae_branch"]

    st.header("AR Flow (UAE)")
    tab1, tab2 = st.tabs(["1. Send Document", "2. Check Status"])

    with tab1:
        st.subheader("Send New Invoice")
        REGION = "UAE"
        
        if f"{REGION}_ar_payload" not in st.session_state:
            st.session_state[f"{REGION}_ar_payload"] = AR_TEMPLATES[REGION]["Custom / Blank"]

        def load_ar_template():
            selected = st.session_state[f"{REGION}_template_dropdown"]
            if "───" not in selected:
                raw_payload = AR_TEMPLATES[REGION][selected]
                try:
                    # Attempt to parse and pretty-print the JSON.
                    parsed_json = json.loads(raw_payload)
                    pretty_payload = json.dumps(parsed_json, indent=4)
                    st.session_state[f"{REGION}_ar_payload"] = pretty_payload
                except json.JSONDecodeError:
                    # Fallback to raw payload if JSON is invalid or blank.
                    st.session_state[f"{REGION}_ar_payload"] = raw_payload

        st.selectbox(
            "Load Sample Payload",
            options=list(AR_TEMPLATES[REGION].keys()),
            key=f"{REGION}_template_dropdown",
            on_change=load_ar_template
        )

        json_input = st.text_area(
            "Invoice JSON", 
            height=300, 
            key=f"{REGION}_ar_payload"
        )

        url = "https://api-sandbox.mea.cleartax.com/einvoice/v1/documents/send"
        params = {"einvoice-type": "SALES"}
        headers = {
            "x-cleartax-auth-token": auth_token, 
            "x-clear-country-code": "ae", 
            "Content-Type": "application/json", 
            "x-clear-trn": trn_number, 
            "x-clear-branch": branch
        }

        try:
            invoice_data = json.loads(json_input)
            b64_str = convert_json_to_b64(invoice_data)
            payload = {"documents": [{"documentData": b64_str, "documentFormat": "JSON"}], "schema": "CLEAR_UNIFIED_SCHEMA"}
            
            # Construct dictionary for the replay modal.
            request_details = {
                "method": "POST",
                "url": url,
                "headers": headers,
                "json": payload,
                "params": params
            }
            
            qs = "&".join([f"{k}={v}" for k, v in params.items()])
            preview_curl = generate_curl("POST", f"{url}?{qs}", headers, payload)
            
            with st.expander("Preview Request cURL", expanded=False):
                st.code(preview_curl, language="bash")
        except json.JSONDecodeError:
            st.info("Paste valid JSON to preview cURL.")
            payload = None
            request_details = None

        if st.button("Send to ClearTax UAE", type="primary"):
            if not payload:
                st.error("Invalid JSON payload.")
                return
                
            track_event("api_call_attempted", {"region": "UAE", "flow": "AR", "action": "send_document"})
            start_time = time.time()
            
            try:
                with st.spinner("Processing..."):
                    response = requests.post(url, headers=headers, params=params, json=payload, timeout=15)
                    resp_data = response.json()
                
                track_event("api_call_completed", {"region": "UAE", "flow": "AR", "status_code": response.status_code, "execution_time": round(time.time() - start_time, 2)})
                log_activity("UAE", "AR", "Send Document", str(response.status_code), preview_curl, request_details)
                st.success(f"Status: {response.status_code}")

                with st.expander("View Response", expanded=True):
                    st.json(resp_data)
                    
                docs = resp_data.get("DocumentResponses", [])
                if docs and docs[0].get("DocumentId"):
                    doc_id = docs[0].get("DocumentId")
                    st.info(f"Document ID {doc_id} generated. Waiting 5s to check status...")
                    
                    my_bar = st.progress(0)
                    for i in range(100):
                        time.sleep(0.05)
                        my_bar.progress(i + 1)
                    my_bar.empty()
                    
                    status_url = f"https://api-sandbox.mea.cleartax.com/einvoice/v1/documents/{doc_id}/status"
                    status_params = {"einvoice-type": "SALES"}
                    status_qs = "&".join([f"{k}={v}" for k, v in status_params.items()])
                    
                    status_request_details = {
                        "method": "GET",
                        "url": status_url,
                        "headers": headers,
                        "json": None,
                        "params": status_params
                    }
                    
                    status_curl = generate_curl("GET", f"{status_url}?{status_qs}", headers)
                    status_resp = requests.get(status_url, headers=headers, params=status_params, timeout=15)
                    
                    log_activity("UAE", "AR", "Auto-Check Status", str(status_resp.status_code), status_curl, status_request_details)
                    st.success("Status retrieved")
                    
                    # Conditionally show cURL only on failure.
                    if status_resp.status_code in [200, 202]:
                        with st.expander("View Status Response", expanded=True):
                            st.json(status_resp.json())
                    else:
                        col3, col4 = st.columns(2)
                        with col3:
                            with st.expander("View Status Response", expanded=True):
                                st.json(status_resp.json())
                        with col4:
                            with st.expander("Failed: Copy Status cURL", expanded=True):
                                st.code(status_curl, language="bash")

            except Exception as e:
                track_event("api_call_error", {"region": "UAE", "flow": "AR", "error_type": str(type(e).__name__)})
                log_activity("UAE", "AR", "Send Document", "ERROR", preview_curl, request_details)
                st.error(f"Error: {e}")

    with tab2:
        st.subheader("Check Document Status")
        col1, col2 = st.columns(2)
        doc_id_input = col1.text_input("Document ID", key="uae_status_doc_id")
        einvoice_type = col2.selectbox("E-Invoice Type", ["SALES", "PURCHASE"], key="uae_status_type")

        if st.button("Check Status"):
            track_event("api_call_attempted", {"region": "UAE", "flow": "AR", "action": "check_status"})
            start_time = time.time()
            
            if doc_id_input:
                status_url = f"https://api-sandbox.mea.cleartax.com/einvoice/v1/documents/{doc_id_input.strip()}/status"
                headers = {
                    "x-cleartax-auth-token": auth_token, 
                    "x-clear-country-code": "ae", 
                    "x-clear-trn": trn_number, 
                    "x-clear-branch": branch
                }
                params = {"einvoice-type": einvoice_type}
                
                status_request_details = {
                    "method": "GET",
                    "url": status_url,
                    "headers": headers,
                    "json": None,
                    "params": params
                }
                
                qs = "&".join([f"{k}={v}" for k, v in params.items()])
                status_curl = generate_curl("GET", f"{status_url}?{qs}", headers)

                with st.spinner("Fetching status..."):
                    try:
                        status_resp = requests.get(status_url, headers=headers, params=params, timeout=15)
                        track_event("api_call_completed", {"region": "UAE", "flow": "AR", "status_code": status_resp.status_code, "execution_time": round(time.time() - start_time, 2)})
                        log_activity("UAE", "AR", "Manual Check Status", str(status_resp.status_code), status_curl, status_request_details)
                        
                        if status_resp.status_code in [200, 202]:
                            st.success("Status retrieved successfully.")
                            with st.expander("View Response", expanded=True):
                                st.json(status_resp.json())
                        else:
                            st.error(f"Failed. Status: {status_resp.status_code}")
                            colA, colB = st.columns(2)
                            with colA:
                                with st.expander("View Response", expanded=True):
                                    st.json(status_resp.json())
                            with colB:
                                with st.expander("Failed: Copy Executed cURL", expanded=True):
                                    st.code(status_curl, language="bash")
                        
                    except Exception as e:
                        track_event("api_call_error", {"region": "UAE", "flow": "AR", "error_type": str(type(e).__name__)})
                        log_activity("UAE", "AR", "Manual Check Status", "ERROR", status_curl, status_request_details)
                        st.error(f"Error: {e}")
            else:
                st.warning("Please provide a Document ID.")
