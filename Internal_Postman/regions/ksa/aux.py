import streamlit as st
import requests
import time
from utils.tracker import track_event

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
        
        if st.button("Add Business Unit"):
            track_event("api_call_attempted", {"region": "KSA", "flow": "AUX", "action": "add_business_unit"})
            
            if new_vat and vat_display and branch_name and org_name:
                try:
                    url = "https://api-sandbox.cleartax.com/middle-east/ksa/einvoicing/v1/businessHierarchy"
                    headers = {"vat": global_vat, "x-cleartax-auth-token": auth_token, "Content-Type": "application/json"}
                    
                    payload = {
                        "Vat": new_vat.strip(),
                        "VatDisplayName": vat_display.strip(),
                        "Branch": branch_name.strip(),
                        "OrganizationUnitName": org_name.strip()
                    }
                    
                    with st.spinner("Adding unit..."):
                        resp = requests.post(url, headers=headers, json=payload, timeout=15)
                        
                        if resp.status_code in [200, 201]:
                            st.success(f"Success! Status: {resp.status_code}")
                            try:
                                st.json(resp.json())
                            except:
                                st.write(resp.text)
                        else:
                            st.error(f"Failed. Status: {resp.status_code}")
                            st.write(resp.text)
                except Exception as e:
                    st.error(f"Error: {e}")
            else:
                st.warning("Please fill out all fields to add a business unit.")

    with tab2:
        st.subheader("Get Auth Token")
        st.write("Ensure your Client Secret is configured on the KSA Home page.")
        
        if st.button("Generate Token"):
            track_event("api_call_attempted", {"region": "KSA", "flow": "AUX", "action": "generate_token"})
            
            if client_secret:
                try:
                    url = "https://api-sandbox.cleartax.com/integration/v1/authz/token"
                    headers = {"x-clear-client-secret": client_secret.strip()}
                    
                    with st.spinner("Requesting new token..."):
                        resp = requests.get(url, headers=headers, timeout=15)
                        
                        if resp.status_code == 200:
                            st.success("Token generated successfully!")
                            st.json(resp.json())
                        else:
                            st.error(f"Failed. Status: {resp.status_code}")
                            st.write(resp.text)
                except Exception as e:
                    st.error(f"Error: {e}")
            else:
                st.warning("Client secret not found. Navigate to the KSA home page to configure it.")