import streamlit as st
import requests
import time
from utils.tracker import track_event
from utils.helpers import generate_curl, log_activity

def render_aux_page():
    if not st.session_state.get("ksa_auth_token") or not st.session_state.get("ksa_vat"):
        st.warning("Please configure your KSA credentials on the Home page.")
        st.stop()

    auth_token = st.session_state["ksa_auth_token"]
    global_vat = st.session_state["ksa_vat"]
    client_secret = st.session_state.get("ksa_client_secret", "")

    st.header("Auxiliary APIs (KSA)")
    
    tab1, tab2 = st.tabs(["1. Add Business Units", "2. Get Auth Token"])

    with tab1:
        st.subheader("Add Business Units API")
        
        col1, col2 = st.columns(2)
        new_vat = col1.text_input("New VAT Number")
        vat_display = col2.text_input("VAT Display Name")
        branch_name = col1.text_input("Branch Name")
        org_name = col2.text_input("Organization Unit (Legal) Name")

        url = "https://api-sandbox.cleartax.com/middle-east/ksa/einvoicing/v1/businessHierarchy"
        headers = {"vat": global_vat, "x-cleartax-auth-token": auth_token, "Content-Type": "application/json"}
        
        payload = {
            "Vat": new_vat.strip(),
            "VatDisplayName": vat_display.strip(),
            "Branch": branch_name.strip(),
            "OrganizationUnitName": org_name.strip()
        }

        # Construct dictionary for the replay modal.
        request_details = {
            "method": "POST",
            "url": url,
            "headers": headers,
            "json": payload if (new_vat or vat_display or branch_name or org_name) else {},
            "params": {}
        }

        if new_vat or vat_display or branch_name or org_name:
            preview_curl = generate_curl("POST", url, headers, payload)
        else:
            preview_curl = generate_curl("POST", url, headers, {})
            
        with st.expander("Preview Request cURL", expanded=False):
            st.code(preview_curl, language="bash")
        
        if st.button("Add Business Unit", type="primary"):
            track_event("api_call_attempted", {"region": "KSA", "flow": "AUX", "action": "add_business_unit"})
            
            if new_vat and vat_display and branch_name and org_name:
                try:
                    with st.spinner("Adding unit..."):
                        resp = requests.post(url, headers=headers, json=payload, timeout=15)
                        log_activity("KSA", "AUX", "Add Business Unit", str(resp.status_code), preview_curl, request_details)
                        
                        if resp.status_code in [200, 201]:
                            st.success(f"Success! Status: {resp.status_code}")
                            with st.expander("View Response", expanded=True):
                                try:
                                    st.json(resp.json())
                                except ValueError:
                                    st.write(resp.text)
                        else:
                            st.error(f"Failed. Status: {resp.status_code}")
                            colA, colB = st.columns(2)
                            with colA:
                                with st.expander("View Response", expanded=True):
                                    st.write(resp.text)
                            with colB:
                                with st.expander("Failed: Copy Executed cURL", expanded=True):
                                    st.code(preview_curl, language="bash")
                except Exception as e:
                    log_activity("KSA", "AUX", "Add Business Unit", "ERROR", preview_curl, request_details)
                    st.error(f"Error: {e}")
            else:
                st.warning("Please fill out all fields to add a business unit.")

    with tab2:
        st.subheader("Get Auth Token")
        st.write("Ensure your Client Secret is configured on the KSA Home page.")
        
        if st.button("Generate Token", type="primary"):
            track_event("api_call_attempted", {"region": "KSA", "flow": "AUX", "action": "generate_token"})
            
            if client_secret:
                url = "https://api-sandbox.cleartax.com/integration/v1/authz/token"
                headers = {"x-clear-client-secret": client_secret.strip()}
                
                # Construct dictionary for the replay modal.
                request_details = {
                    "method": "GET",
                    "url": url,
                    "headers": headers,
                    "json": None,
                    "params": {}
                }
                
                curl_command = generate_curl("GET", url, headers)
                
                try:
                    with st.spinner("Requesting new token..."):
                        resp = requests.get(url, headers=headers, timeout=15)
                        log_activity("KSA", "AUX", "Generate Token", str(resp.status_code), curl_command, request_details)
                        
                        if resp.status_code == 200:
                            st.success("Token generated successfully!")
                            with st.expander("View Response", expanded=True):
                                st.json(resp.json())
                        else:
                            st.error(f"Failed. Status: {resp.status_code}")
                            colA, colB = st.columns(2)
                            with colA:
                                with st.expander("View Response", expanded=True):
                                    st.write(resp.text)
                            with colB:
                                with st.expander("Failed: Copy Executed cURL", expanded=True):
                                    st.code(curl_command, language="bash")
                except Exception as e:
                    log_activity("KSA", "AUX", "Generate Token", "ERROR", curl_command, request_details)
                    st.error(f"Error: {e}")
            else:
                st.warning("Client secret not found. Navigate to the KSA home page to configure it.")
