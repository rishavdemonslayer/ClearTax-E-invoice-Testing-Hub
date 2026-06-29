import streamlit as st
import requests

st.set_page_config(page_title="Workspace Tool", layout="wide")

st.header("Workspace Configuration")
st.markdown("---")

API_URL = "https://businesshierarchy-prod-oci-mea-http.internal.cleartax.co/api/internal/workspace/upsert-account-details"

workspace_id = st.text_input("Workspace ID")

if st.button("Submit", type="primary"):
    if workspace_id:
        with st.spinner("Processing..."):
            headers = {
                "x-cleartax-user": "Aneesh",
                "Content-Type": "application/json"
            }
            
            payload = {
                "workspaceIds": [
                    workspace_id.strip()
                ],
                "isDemoWorkspace": True
            }
            
            try:
                response = requests.post(API_URL, headers=headers, json=payload, timeout=15)
                
                if response.status_code in [200, 201, 202, 204]:
                    st.success(f"Status Code: {response.status_code}")
                else:
                    st.error(f"Failed. Status Code: {response.status_code}")
                    
                try:
                    st.json(response.json())
                except ValueError:
                    st.text(response.text)
                    
            except Exception as e:
                st.error(f"Request failed: {e}")
    else:
        st.warning("Please provide a Workspace ID.")