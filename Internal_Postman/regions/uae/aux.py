import streamlit as st
import requests
from utils.tracker import track_event
from utils.helpers import generate_curl, log_activity
from streamlit_pdf_viewer import pdf_viewer

def render_aux_page():
    if not st.session_state.get("uae_auth_token") or not st.session_state.get("uae_trn"):
        st.warning("Please configure your UAE credentials on the Home page.")
        st.stop()

    auth_token = st.session_state["uae_auth_token"]
    trn_number = st.session_state["uae_trn"]
    branch = st.session_state["uae_branch"]

    st.header("Auxiliary Tools (UAE)")
    tab1, tab2, tab3 = st.tabs(["Download PDF", "Send Email", "Generate Auth Token"])

    with tab1:
        st.subheader("Download Document PDF")
        doc_id_pdf = st.text_input("Document ID:", key="uae_pdf_doc_id")
        einvoice_type_pdf = st.selectbox("E-Invoice Type:", ["SALES", "PURCHASE"], key="uae_pdf_type")
        
        if st.button("Fetch PDF"):
            track_event("api_call_attempted", {"region": "UAE", "flow": "AUX", "action": "download_pdf"})
            if doc_id_pdf:
                url = "https://api-sandbox.mea.cleartax.com/einvoice/v1/documents/print"
                headers = {
                    "x-cleartax-auth-token": auth_token, 
                    "x-clear-trn": trn_number, 
                    "x-clear-country-code": "ae", 
                    "x-clear-branch": branch, 
                    "Content-Type": "application/json"
                }
                params = {
                    "document-id": doc_id_pdf.strip(), 
                    "einvoice-type": einvoice_type_pdf
                }
                
                request_details = {
                    "method": "GET",
                    "url": url,
                    "headers": headers,
                    "json": None,
                    "params": params
                }
                
                qs = "&".join([f"{k}={v}" for k, v in params.items()])
                curl_command = generate_curl("GET", f"{url}?{qs}", headers)
                
                with st.spinner("Downloading PDF..."):
                    try:
                        resp = requests.get(url, headers=headers, params=params, timeout=15)
                        log_activity("UAE", "AUX", "Download PDF", str(resp.status_code), curl_command, request_details)
                        
                        if resp.status_code == 200:
                            st.success("PDF fetched successfully!")
                            st.download_button("Download PDF", data=resp.content, file_name=f"{doc_id_pdf}.pdf", mime="application/pdf")
                            st.write("### PDF Preview")
                            pdf_viewer(input=resp.content, width=700)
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
                        log_activity("UAE", "AUX", "Download PDF", "ERROR", curl_command, request_details)
                        st.error(f"Error: {e}")

    with tab2:
        st.subheader("Send Invoice via Email")
        
        st.write("##### Document Details")
        email_doc_id = st.text_input("Document ID to attach:", key="uae_email_doc_id")
        einvoice_type_email = st.selectbox("E-Invoice Type:", ["SALES", "PURCHASE"], key="uae_email_type")
        
        st.write("---")
        st.write("##### Contact List")
        num_emails = st.number_input("How many emails?", min_value=1, max_value=10, value=1, key="uae_num_emails")
        
        contacts = []
        for i in range(int(num_emails)):
            c1, c2 = st.columns([3, 1])
            addr = c1.text_input(f"Email Address {i+1}", key=f"uae_email_addr_{i}")
            rec_type = c2.selectbox(f"Type {i+1}", ["TO", "CC", "BCC", "REPLY TO"], key=f"uae_email_type_sel_{i}")
            
            if addr:
                contacts.append({"Email": addr.strip(), "EmailRecipientType": rec_type})

        url = "https://api-sandbox.mea.cleartax.com/einvoice/v1/emails/send"
        headers = {
            "x-cleartax-auth-token": auth_token, 
            "x-clear-trn": trn_number, 
            "x-clear-country-code": "ae", 
            "x-clear-branch": branch, 
            "x-einvoice-type": einvoice_type_email, 
            "Content-Type": "application/json"
        }
        params = {"einvoice-type": einvoice_type_email}
        payload = {
            "Attachments": {"documentIds": [email_doc_id.strip() if email_doc_id else ""], "printTemplateId": "2"},
            "PreviewDetails": {
                "Template": {"Id": "invoice_generate_template_ae", "Type": "INVOICE_GENERATED", "Subject": "Invoice", "Content": "Please find attached."},
                "CounterParties": [{"Contacts": contacts}]
            }
        }
        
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
        
        if st.button("Send Email", type="primary"):
            track_event("api_call_attempted", {"region": "UAE", "flow": "AUX", "action": "send_email"})
            
            if email_doc_id and contacts:
                with st.spinner("Sending..."):
                    try:
                        resp = requests.post(url, headers=headers, params=params, json=payload, timeout=15)
                        log_activity("UAE", "AUX", "Send Email", str(resp.status_code), preview_curl, request_details)
                        
                        if resp.status_code in [200, 202]:
                            st.success(f"Status: {resp.status_code}")
                            with st.expander("View Response", expanded=True):
                                try: 
                                    st.json(resp.json())
                                except json.JSONDecodeError: 
                                    st.write(resp.text)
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
                                    st.code(preview_curl, language="bash")
                    except Exception as e:
                        log_activity("UAE", "AUX", "Send Email", "ERROR", preview_curl, request_details)
                        st.error(f"Error: {e}")
            else:
                st.warning("Please provide a Document ID and at least one valid email address.")

    with tab3:
        st.subheader("Generate New Auth Token")
        client_secret = st.text_input("Client Secret", type="password", key="uae_secret")
        if st.button("Generate Token"):
            track_event("api_call_attempted", {"region": "UAE", "flow": "AUX", "action": "generate_token"})
            if client_secret:
                url = "https://api-sandbox.mea.cleartax.com/integration/v1/authz/token"
                headers = {"x-clear-client-secret": client_secret.strip()}
                
                request_details = {
                    "method": "GET",
                    "url": url,
                    "headers": headers,
                    "json": None,
                    "params": None
                }
                
                curl_command = generate_curl("GET", url, headers)
                
                with st.spinner("Requesting..."):
                    try:
                        resp = requests.get(url, headers=headers, timeout=15)
                        log_activity("UAE", "AUX", "Generate Token", str(resp.status_code), curl_command, request_details)
                        
                        if resp.status_code == 200:
                            st.success("Success!")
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
                        log_activity("UAE", "AUX", "Generate Token", "ERROR", curl_command, request_details)
                        st.error(f"Error: {e}")
            else:
                st.warning("Please provide a Client Secret.")
