import streamlit as st
import requests
import json
import base64
import time
from utils.tracker import track_event

# Helper function to convert raw JSON to Base64
def convert_json_to_b64(data_dict):
    json_str = json.dumps(data_dict)
    b64_bytes = base64.b64encode(json_str.encode('utf-8'))
    return b64_bytes.decode('utf-8')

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
        
        if st.button("Submit & Check Status", type="primary"):
            track_event("api_call_attempted", {"region": "FR", "flow": "AR", "action": "submit_sales"})
            try:
                # 1. Parse the raw JSON
                raw_invoice_data = json.loads(json_input)
                
                # 2. Convert to Base64
                b64_str = convert_json_to_b64(raw_invoice_data)
                
                # 3. Construct the ClearTax Wrapper Payload
                doc_obj = {
                    "documentData": b64_str,
                    "documentFormat": "JSON"
                }
                if unique_id:
                    doc_obj["uniqueIdentifier"] = unique_id.strip()
                    
                payload = {
                    "documents": [doc_obj],
                    "schema": "CLEAR_UNIFIED_SCHEMA"
                }
                
                headers = get_fr_headers()
                headers["x-einvoice-type"] = "SALES"
                
                with st.spinner("Submitting Invoice..."):
                    url = "https://api-sandbox.fr.cleartax.com/einvoice/v1/documents/send"
                    resp = requests.post(url, headers=headers, json=payload, timeout=15)
                    st.success(f"Submit Status: {resp.status_code}")
                    
                    try:
                        resp_data = resp.json()
                        with st.expander("View Submit Response"):
                            st.json(resp_data)
                            
                        doc_id = None
                        if "DocumentResponses" in resp_data and len(resp_data["DocumentResponses"]) > 0:
                            doc_id = resp_data["DocumentResponses"][0].get("DocumentId")
                            
                        # 4. Auto-fetch status if we got a valid Document ID
                        if doc_id:
                            st.info(f"Document ID {doc_id} acquired. Fetching status...")
                            time.sleep(2)
                            
                            status_url = f"https://api-sandbox.fr.cleartax.com/einvoice/v1/documents/{doc_id}/status"
                            status_resp = requests.get(status_url, headers=headers, params={"einvoice-type": "SALES"}, timeout=15)
                            st.success("Status retrieved!")
                            st.json(status_resp.json())
                    except json.JSONDecodeError:
                        st.write(resp.text)
            except json.JSONDecodeError:
                st.error("Invalid JSON format. Please check your payload.")
            except Exception as e:
                st.error(f"Error: {e}")

    with tab2:
        st.subheader("E-Reporting Upload")
        inv_type = st.selectbox("E-Invoice Type", ["SALES_B2B_EREPORT", "PURCHASE_B2B_EREPORT", "SALES_B2C_EREPORT"])
        ereport_unique_id = st.text_input("Unique Identifier (Optional)", key="fr_ereport_uid")
        ereport_input = st.text_area("Raw E-Reporting JSON", height=250, key="fr_ar_ereport")
        
        if st.button("Upload Document"):
            track_event("api_call_attempted", {"region": "FR", "flow": "AR", "action": "upload_ereport"})
            try:
                # 1. Parse and convert to Base64
                raw_ereport_data = json.loads(ereport_input)
                b64_str = convert_json_to_b64(raw_ereport_data)
                
                # 2. Construct the ClearTax Wrapper Payload
                doc_obj = {
                    "documentData": b64_str,
                    "documentFormat": "JSON"
                }
                if ereport_unique_id:
                    doc_obj["uniqueIdentifier"] = ereport_unique_id.strip()
                    
                payload = {
                    "documents": [doc_obj],
                    "schema": "CLEAR_UNIFIED_SCHEMA"
                }
                
                headers = get_fr_headers()
                headers["x-einvoice-type"] = inv_type
                
                with st.spinner("Uploading..."):
                    url = "https://api-sandbox.fr.cleartax.com/einvoice/v1/documents/upload"
                    resp = requests.post(url, headers=headers, params={"einvoice-type": inv_type}, json=payload, timeout=15)
                    st.success(f"Status: {resp.status_code}")
                    try:
                        st.json(resp.json())
                    except:
                        st.write(resp.text)
            except json.JSONDecodeError:
                st.error("Invalid JSON format. Please check your payload.")
            except Exception as e:
                st.error(f"Error: {e}")

    with tab3:
        st.subheader("Check Status by Document ID")
        doc_id_input = st.text_input("Document ID")
        if st.button("Get Status"):
            track_event("api_call_attempted", {"region": "FR", "flow": "AR", "action": "get_status"})
            if doc_id_input:
                try:
                    headers = get_fr_headers()
                    headers["x-einvoice-type"] = "SALES"
                    url = f"https://api-sandbox.fr.cleartax.com/einvoice/v1/documents/{doc_id_input.strip()}/status"
                    
                    with st.spinner("Fetching..."):
                        resp = requests.get(url, headers=headers, params={"einvoice-type": "SALES"}, timeout=15)
                        st.success(f"Status: {resp.status_code}")
                        st.json(resp.json())
                except Exception as e:
                    st.error(f"Error: {e}")
            else:
                st.warning("Provide a Document ID.")