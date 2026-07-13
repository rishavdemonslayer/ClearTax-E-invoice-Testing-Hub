import streamlit as st
import requests
import json
import base64
import time
from utils.tracker import track_event
from utils.helpers import generate_curl, log_activity

def convert_json_to_b64(data_dict):
    json_str = json.dumps(data_dict)
    return base64.b64encode(json_str.encode('utf-8')).decode('utf-8')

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

def render_ar_page():
    if not st.session_state.get("fr_auth_token") or not st.session_state.get("fr_siren"):
        st.warning("Please configure your France credentials on the Home page.")
        st.stop()

    st.header("AR Flow (France)")
    tab1, tab2, tab3 = st.tabs(["1. Submit Invoice (Sales)", "2. B2B / B2C E-Reporting", "3. Check Invoice Status"])

    with tab1:
        st.subheader("Submit Invoice (SALES)")
        unique_id = st.text_input("Unique Identifier (Optional)", help="e.g. 732829320_TEST-SALES-001")
        json_input = st.text_area("Raw Invoice JSON", height=300, key="fr_ar_sales")
        
        url = "https://api-sandbox.fr.cleartax.com/einvoice/v1/documents/send"
        headers = get_fr_headers()
        headers["x-einvoice-type"] = "SALES"
        
        try:
            raw_invoice_data = json.loads(json_input)
            b64_str = convert_json_to_b64(raw_invoice_data)
            doc_obj = {"documentData": b64_str, "documentFormat": "JSON"}
            if unique_id: doc_obj["uniqueIdentifier"] = unique_id.strip()
            
            payload = {"documents": [doc_obj], "schema": "CLEAR_UNIFIED_SCHEMA"}
            preview_curl = generate_curl("POST", url, headers, payload)
            
            with st.expander("Preview Request cURL", expanded=False):
                st.code(preview_curl, language="bash")
        except json.JSONDecodeError:
            st.info("Paste valid JSON to preview cURL.")
            payload = None

        if st.button("Submit & Check Status", type="primary"):
            if not payload:
                st.error("Invalid JSON payload.")
                return
                
            track_event("api_call_attempted", {"region": "FR", "flow": "AR", "action": "submit_sales"})
            try:
                with st.spinner("Submitting Invoice..."):
                    resp = requests.post(url, headers=headers, json=payload, timeout=15)
                    log_activity("FR", "AR", "Submit Sales", str(resp.status_code), preview_curl)
                    st.success(f"Submit Status: {resp.status_code}")
                    
                    try:
                        resp_data = resp.json()
                        with st.expander("View Submit Response", expanded=True):
                            st.json(resp_data)
                            
                        doc_id = None
                        if "DocumentResponses" in resp_data and len(resp_data["DocumentResponses"]) > 0:
                            doc_id = resp_data["DocumentResponses"][0].get("DocumentId")
                            
                        if doc_id:
                            st.info(f"Document ID {doc_id} acquired. Fetching status...")
                            time.sleep(2)
                            
                            status_url = f"https://api-sandbox.fr.cleartax.com/einvoice/v1/documents/{doc_id}/status"
                            status_curl = generate_curl("GET", f"{status_url}?einvoice-type=SALES", headers)
                            status_resp = requests.get(status_url, headers=headers, params={"einvoice-type": "SALES"}, timeout=15)
                            
                            log_activity("FR", "AR", "Auto-Check Status", str(status_resp.status_code), status_curl)
                            st.success("Status retrieved!")
                            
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
                    except json.JSONDecodeError:
                        st.write(resp.text)
            except Exception as e:
                log_activity("FR", "AR", "Submit Sales", "ERROR", preview_curl)
                st.error(f"Error: {e}")

    with tab2:
        st.subheader("E-Reporting Upload")
        inv_type = st.selectbox("E-Invoice Type", ["SALES_B2B_EREPORT", "PURCHASE_B2B_EREPORT", "SALES_B2C_EREPORT"])
        ereport_unique_id = st.text_input("Unique Identifier (Optional)", key="fr_ereport_uid")
        ereport_input = st.text_area("Raw E-Reporting JSON", height=250, key="fr_ar_ereport")
        
        url = "https://api-sandbox.fr.cleartax.com/einvoice/v1/documents/upload"
        headers = get_fr_headers()
        headers["x-einvoice-type"] = inv_type
        
        try:
            raw_ereport_data = json.loads(ereport_input)
            b64_str = convert_json_to_b64(raw_ereport_data)
            doc_obj = {"documentData": b64_str, "documentFormat": "JSON"}
            if ereport_unique_id: doc_obj["uniqueIdentifier"] = ereport_unique_id.strip()
            
            payload = {"documents": [doc_obj], "schema": "CLEAR_UNIFIED_SCHEMA"}
            ereport_curl = generate_curl("POST", f"{url}?einvoice-type={inv_type}", headers, payload)
            
            with st.expander("Preview Request cURL", expanded=False):
                st.code(ereport_curl, language="bash")
        except json.JSONDecodeError:
            st.info("Paste valid JSON to preview cURL.")
            payload = None
        
        if st.button("Upload Document"):
            if not payload:
                st.error("Invalid JSON payload.")
                return
                
            track_event("api_call_attempted", {"region": "FR", "flow": "AR", "action": "upload_ereport"})
            try:
                with st.spinner("Uploading..."):
                    resp = requests.post(url, headers=headers, params={"einvoice-type": inv_type}, json=payload, timeout=15)
                    log_activity("FR", "AR", "E-Reporting Upload", str(resp.status_code), ereport_curl)
                    st.success(f"Status: {resp.status_code}")
                    
                    if resp.status_code in [200, 202]:
                        with st.expander("View Response", expanded=True):
                            try: st.json(resp.json())
                            except: st.write(resp.text)
                    else:
                        colA, colB = st.columns(2)
                        with colA:
                            with st.expander("View Response", expanded=True):
                                try: st.json(resp.json())
                                except: st.write(resp.text)
                        with colB:
                            with st.expander("Failed: Copy Executed cURL", expanded=True):
                                st.code(ereport_curl, language="bash")
            except Exception as e:
                log_activity("FR", "AR", "E-Reporting Upload", "ERROR", ereport_curl)
                st.error(f"Error: {e}")

    with tab3:
        st.subheader("Check Status by Document ID")
        doc_id_input = st.text_input("Document ID")
        
        if st.button("Get Status"):
            track_event("api_call_attempted", {"region": "FR", "flow": "AR", "action": "get_status"})
            if doc_id_input:
                headers = get_fr_headers()
                headers["x-einvoice-type"] = "SALES"
                url = f"https://api-sandbox.fr.cleartax.com/einvoice/v1/documents/{doc_id_input.strip()}/status"
                status_curl = generate_curl("GET", f"{url}?einvoice-type=SALES", headers)
                
                try:
                    with st.spinner("Fetching..."):
                        resp = requests.get(url, headers=headers, params={"einvoice-type": "SALES"}, timeout=15)
                        log_activity("FR", "AR", "Manual Check Status", str(resp.status_code), status_curl)
                        st.success(f"Status: {resp.status_code}")
                        
                        if resp.status_code in [200, 202]:
                            with st.expander("View Response", expanded=True):
                                st.json(resp.json())
                        else:
                            colA, colB = st.columns(2)
                            with colA:
                                with st.expander("View Response", expanded=True):
                                    st.json(resp.json())
                            with colB:
                                with st.expander("Failed: Copy Executed cURL", expanded=True):
                                    st.code(status_curl, language="bash")
                except Exception as e:
                    log_activity("FR", "AR", "Manual Check Status", "ERROR", status_curl)
                    st.error(f"Error: {e}")
            else:
                st.warning("Provide a Document ID.")
