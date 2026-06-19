import streamlit as st
import requests
from utils.tracker import track_event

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
        
        if st.button("Query Documents"):
            track_event("api_call_attempted", {"region": "FR", "flow": "AP", "action": "query_metadata"})
            try:
                headers = get_fr_headers()
                headers["einvoice-type"] = inv_type
                url = "https://api-sandbox.fr.cleartax.com/einvoice/v1/documents/query"
                params = {"einvoice-type": inv_type, "start-date": start_date, "end-date": end_date}
                
                with st.spinner("Querying..."):
                    resp = requests.get(url, headers=headers, params=params, timeout=15)
                    st.success(f"Status: {resp.status_code}")
                    st.json(resp.json())
            except Exception as e:
                st.error(f"Error: {e}")

    with tab2:
        st.subheader("Get Document JSON")
        st.write("Provide either the Document Number or Document ID.")
        
        doc_type = st.selectbox("E-Invoice Type", ["PURCHASE", "SALES"], key="fr_json_type")
        col1, col2 = st.columns(2)
        doc_num = col1.text_input("Document Number (Optional)")
        doc_id = col2.text_input("Document ID (Optional)")
        
        if st.button("Fetch JSON"):
            track_event("api_call_attempted", {"region": "FR", "flow": "AP", "action": "get_json"})
            if doc_num or doc_id:
                try:
                    headers = get_fr_headers()
                    headers["einvoice-type"] = doc_type
                    url = "https://api-sandbox.fr.cleartax.com/einvoice/v1/documents"
                    
                    params = {"einvoice-type": doc_type}
                    if doc_num: params["document-number"] = doc_num.strip()
                    if doc_id: params["document-id"] = doc_id.strip()
                    
                    with st.spinner("Fetching..."):
                        resp = requests.get(url, headers=headers, params=params, timeout=15)
                        st.success(f"Status: {resp.status_code}")
                        st.json(resp.json())
                except Exception as e:
                    st.error(f"Error: {e}")
            else:
                st.warning("Provide either a Document Number or a Document ID.")