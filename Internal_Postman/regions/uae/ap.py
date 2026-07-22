import streamlit as st
import requests
import time
from utils.tracker import track_event
from utils.helpers import generate_curl, log_activity

def render_ap_page():
    if not st.session_state.get("uae_auth_token") or not st.session_state.get("uae_trn"):
        st.warning("Please configure your UAE credentials on the Home page.")
        st.stop()

    auth_token = st.session_state["uae_auth_token"]
    trn_number = st.session_state["uae_trn"]
    branch = st.session_state["uae_branch"]

    st.header("Fetch Invoices (UAE AP)")
    tab1, tab2 = st.tabs(["Query Documents", "Get Document by ID"])

    with tab1:
        col1, col2 = st.columns(2)
        start_date = col1.date_input("Start Date").strftime('%Y-%m-%d')
        end_date = col2.date_input("End Date").strftime('%Y-%m-%d')
        
        col3, col4, col5 = st.columns(3)
        einvoice_type = col3.selectbox("E-Invoice Type", ["PURCHASE", "SALES"], key="uae_query_type")
        page_number = col4.number_input("Page Number", min_value=0, value=0, step=1)
        page_size = col5.number_input("Page Size", min_value=1, max_value=100, value=10, step=1)
        
        if st.button("Query Metadata"):
            track_event("api_call_attempted", {"region": "UAE", "flow": "AP", "action": "query_docs"})
            start_time = time.time()
            
            url = "https://api-sandbox.mea.cleartax.com/einvoice/v1/documents/query"
            headers = {
                "x-cleartax-auth-token": auth_token, 
                "x-clear-country-code": "ae", 
                "Content-Type": "application/json", 
                "x-clear-trn": trn_number, 
                "x-clear-branch": branch
            }
            params = {
                "start-date": start_date, 
                "end-date": end_date, 
                "einvoice-type": einvoice_type, 
                "page-number": page_number, 
                "page-size": page_size
            }
            
            qs = "&".join([f"{k}={v}" for k, v in params.items()])
            curl_command = generate_curl("GET", f"{url}?{qs}", headers)
            
            # Construct dictionary for the replay modal.
            request_details = {
                "method": "GET",
                "url": url,
                "headers": headers,
                "json": None,
                "params": params
            }
            
            with st.spinner("Fetching..."):
                try:
                    resp = requests.get(url, headers=headers, params=params, timeout=15)
                    track_event("api_call_completed", {"region": "UAE", "flow": "AP", "status_code": resp.status_code, "execution_time": round(time.time() - start_time, 2)})
                    log_activity("UAE", "AP", "Query Documents", str(resp.status_code), curl_command, request_details)
                    
                    if resp.status_code == 200:
                        st.success(f"Status: {resp.status_code}")
                        with st.expander("View Response", expanded=True):
                            st.json(resp.json())
                    else:
                        st.error(f"Failed. Status: {resp.status_code}")
                        colA, colB = st.columns(2)
                        with colA:
                            with st.expander("View Response", expanded=True):
                                try: 
                                    st.json(resp.json())
                                except json.JSONDecodeError: 
                                    st.write(resp.text)
                        with colB:
                            with st.expander("Failed: Copy Executed cURL", expanded=True):
                                st.code(curl_command, language="bash")
                except Exception as e:
                    track_event("api_call_error", {"region": "UAE", "flow": "AP", "error_type": str(type(e).__name__)})
                    log_activity("UAE", "AP", "Query Documents", "ERROR", curl_command, request_details)
                    st.error(f"Error: {e}")
            
    with tab2:
        doc_number = st.text_input("Document Number:")
        doc_einvoice_type = st.selectbox("E-Invoice Type", ["PURCHASE", "SALES"], key="uae_doc_type")
        
        if st.button("Fetch Document Data"):
            track_event("api_call_attempted", {"region": "UAE", "flow": "AP", "action": "get_doc"})
            start_time = time.time()
            if doc_number:
                url = "https://api-sandbox.mea.cleartax.com/einvoice/v1/documents"
                headers = {
                    "x-cleartax-auth-token": auth_token, 
                    "x-clear-trn": trn_number, 
                    "x-clear-country-code": "ae", 
                    "x-clear-branch": branch, 
                    "Content-Type": "application/json"
                }
                params = {
                    "document-number": doc_number.strip(), 
                    "einvoice-type": doc_einvoice_type, 
                    "country-code": "ae"
                }
                
                qs = "&".join([f"{k}={v}" for k, v in params.items()])
                curl_command = generate_curl("GET", f"{url}?{qs}", headers)
                
                # Construct dictionary for the replay modal.
                request_details = {
                    "method": "GET",
                    "url": url,
                    "headers": headers,
                    "json": None,
                    "params": params
                }
                
                with st.spinner("Fetching..."):
                    try:
                        resp = requests.get(url, headers=headers, params=params, timeout=15)
                        track_event("api_call_completed", {"region": "UAE", "flow": "AP", "status_code": resp.status_code, "execution_time": round(time.time() - start_time, 2)})
                        log_activity("UAE", "AP", "Get Document by ID", str(resp.status_code), curl_command, request_details)
                        
                        if resp.status_code == 200:
                            st.success(f"Status: {resp.status_code}")
                            with st.expander("View Response", expanded=True):
                                st.json(resp.json())
                        else:
                            st.error(f"Failed. Status: {resp.status_code}")
                            colA, colB = st.columns(2)
                            with colA:
                                with st.expander("View Response", expanded=True):
                                    try: 
                                        st.json(resp.json())
                                    except json.JSONDecodeError: 
                                        st.write(resp.text)
                            with colB:
                                with st.expander("Failed: Copy Executed cURL", expanded=True):
                                    st.code(curl_command, language="bash")
                    except Exception as e:
                        log_activity("UAE", "AP", "Get Document by ID", "ERROR", curl_command, request_details)
                        st.error(f"Error: {e}")
            else:
                st.warning("Enter a document number.")
