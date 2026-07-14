import streamlit as st
import requests
from utils.tracker import track_event
from utils.helpers import generate_curl, log_activity

def get_fr_headers():
    headers = {
        "x-clear-country-code": "FR",
        "x-cleartax-auth-token": st.session_state["fr_auth_token"],
        "x-clear-siren": st.session_state["fr_siren"],
        "Content-Type": "application/json"
    }
    if st.session_state.get("fr_siret"):
        headers["x-clear-siret"] = st.session_state["fr_siret"]
    return headers

def render_ap_page():
    if not st.session_state.get("fr_auth_token") or not st.session_state.get("fr_siren"):
        st.warning("Please configure your France credentials on the Home page.")
        st.stop()

    st.header("AP Flow (France)")
    tab1, tab2 = st.tabs(["1. Get Document Metadata", "2. Get Purchase Document JSON"])

    with tab1:
        st.subheader("Query Document Metadata")
        col1, col2, col3 = st.columns(3)
        inv_type = col1.selectbox("E-Invoice Type", ["PURCHASE", "SALES"], key="fr_query_type")
        start_date = col2.date_input("Start Date").strftime('%Y-%m-%d')
        end_date = col3.date_input("End Date").strftime('%Y-%m-%d')
        
        if st.button("Query Documents", type="primary"):
            track_event("api_call_attempted", {"region": "FR", "flow": "AP", "action": "query_metadata"})
            
            headers = get_fr_headers()
            headers["einvoice-type"] = inv_type
            url = "https://api-sandbox.fr.cleartax.com/einvoice/v1/documents/query"
            params = {"einvoice-type": inv_type, "start-date": start_date, "end-date": end_date}
            
            qs = "&".join([f"{k}={v}" for k, v in params.items()])
            curl_command = generate_curl("GET", f"{url}?{qs}", headers)
            
            try:
                with st.spinner("Querying..."):
                    resp = requests.get(url, headers=headers, params=params, timeout=15)
                    log_activity("FR", "AP", "Query Metadata", str(resp.status_code), curl_command)
                    
                    if resp.status_code in [200, 202]:
                        st.success(f"Status: {resp.status_code}")
                        with st.expander("View Response", expanded=True):
                            st.json(resp.json())
                    else:
                        st.error(f"Failed. Status: {resp.status_code}")
                        colA, colB = st.columns(2)
                        with colA:
                            with st.expander("View Response", expanded=True):
                                try: st.json(resp.json())
                                except: st.write(resp.text)
                        with colB:
                            with st.expander("Failed: Copy Executed cURL", expanded=True):
                                st.code(curl_command, language="bash")
            except Exception as e:
                log_activity("FR", "AP", "Query Metadata", "ERROR", curl_command)
                st.error(f"Error: {e}")

    with tab2:
        st.subheader("Get Document JSON")
        st.write("Provide either the Document Number or Document ID.")
        
        doc_type = st.selectbox("E-Invoice Type", ["PURCHASE", "SALES"], key="fr_json_type")
        col1, col2 = st.columns(2)
        doc_num = col1.text_input("Document Number (Optional)")
        doc_id = col2.text_input("Document ID (Optional)")
        
        if st.button("Fetch JSON", type="primary"):
            track_event("api_call_attempted", {"region": "FR", "flow": "AP", "action": "get_json"})
            
            if doc_num or doc_id:
                headers = get_fr_headers()
                headers["einvoice-type"] = doc_type
                url = "https://api-sandbox.fr.cleartax.com/einvoice/v1/documents"
                
                params = {"einvoice-type": doc_type}
                if doc_num: params["document-number"] = doc_num.strip()
                if doc_id: params["document-id"] = doc_id.strip()
                
                qs = "&".join([f"{k}={v}" for k, v in params.items()])
                curl_command = generate_curl("GET", f"{url}?{qs}", headers)
                
                try:
                    with st.spinner("Fetching..."):
                        resp = requests.get(url, headers=headers, params=params, timeout=15)
                        log_activity("FR", "AP", "Get Document JSON", str(resp.status_code), curl_command)
                        
                        if resp.status_code in [200, 202]:
                            st.success(f"Status: {resp.status_code}")
                            with st.expander("View Response", expanded=True):
                                st.json(resp.json())
                        else:
                            st.error(f"Failed. Status: {resp.status_code}")
                            colA, colB = st.columns(2)
                            with colA:
                                with st.expander("View Response", expanded=True):
                                    try: st.json(resp.json())
                                    except: st.write(resp.text)
                            with colB:
                                with st.expander("Failed: Copy Executed cURL", expanded=True):
                                    st.code(curl_command, language="bash")
                except Exception as e:
                    log_activity("FR", "AP", "Get Document JSON", "ERROR", curl_command)
                    st.error(f"Error: {e}")
            else:
                st.warning("Provide either a Document Number or a Document ID.")
