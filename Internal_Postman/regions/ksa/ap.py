import streamlit as st
import requests
import time
import json
from utils.tracker import track_event
from utils.helpers import generate_curl, log_activity
from streamlit_pdf_viewer import pdf_viewer

def render_ap_page():
    if not st.session_state.get("ksa_auth_token") or not st.session_state.get("ksa_vat"):
        st.warning("Please configure your KSA credentials on the Home page.")
        st.stop()

    auth_token = st.session_state["ksa_auth_token"]
    vat_number = st.session_state["ksa_vat"]

    st.header("PDF & Email Workflows (KSA)")
    
    tab1, tab2, tab3 = st.tabs(["1. Get E-Invoice PDF", "2. Get PDF/A-3", "3. Send Email"])

    with tab1:
        st.subheader("Get E-Invoice PDF")
        
        col1, col2 = st.columns(2)
        inv_num = col1.text_input("Invoice Number", key="pdf_inv_num")
        inv_type = col2.text_input("Invoice Type", value="INV", key="pdf_inv_type")
        issue_date = col1.date_input("Issue Date", key="pdf_issue_date").strftime('%Y-%m-%d')
        template_id = col2.text_input("Template ID (Optional)", key="pdf_template_id")
        
        if st.button("Fetch PDF"):
            track_event("api_call_attempted", {"region": "KSA", "flow": "AP", "action": "get_pdf"})
            start_time = time.time()
            
            if inv_num:
                url = "https://api-sandbox.cleartax.com/middle-east/ksa/einvoicing/v2/einvoices/print"
                headers = {"vat": vat_number, "x-cleartax-auth-token": auth_token}
                params = {
                    "invoiceNumber": inv_num.strip(), 
                    "invoiceType": inv_type.strip(), 
                    "issueDate": issue_date, 
                    "vat": vat_number
                }
                
                if template_id:
                    params["templateId"] = template_id.strip()
                    
                # Construct dictionary for the replay modal.
                request_details = {
                    "method": "GET",
                    "url": url,
                    "headers": headers,
                    "json": None,
                    "params": params
                }
                    
                qs = "&".join([f"{k}={v}" for k, v in params.items()])
                curl_command = generate_curl("GET", f"{url}?{qs}", headers)
                    
                try:
                    with st.spinner("Fetching PDF..."):
                        resp = requests.get(url, headers=headers, params=params, timeout=15)
                        track_event("api_call_completed", {"region": "KSA", "flow": "AP", "status_code": resp.status_code, "execution_time": round(time.time() - start_time, 2)})
                        log_activity("KSA", "AP", "Get PDF", str(resp.status_code), curl_command, request_details)
                        
                        if resp.status_code == 200:
                            st.success("Success!")
                            st.download_button("Download PDF", data=resp.content, file_name=f"{inv_num}.pdf", mime="application/pdf")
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
                    log_activity("KSA", "AP", "Get PDF", "ERROR", curl_command, request_details)
                    st.error(f"Error: {e}")
            else:
                st.warning("Invoice Number is required.")

    with tab2:
        st.subheader("Get E-Invoice PDF/A-3")
        
        col1, col2 = st.columns(2)
        inv_num_a3 = col1.text_input("Invoice Number", key="a3_inv_num")
        inv_type_a3 = col2.text_input("Invoice Type", value="INV", key="a3_inv_type")
        issue_date_a3 = col1.date_input("Issue Date", key="a3_issue_date").strftime('%Y-%m-%d')
        st.text_input("PDF Response Type", value="PDF_FILE", disabled=True, key="a3_resp_type")
        
        uploaded_file = st.file_uploader("Upload Base PDF", type=["pdf"])
        
        if st.button("Generate PDF/A-3"):
            track_event("api_call_attempted", {"region": "KSA", "flow": "AP", "action": "get_pdf_a3"})
            start_time = time.time()
            
            if inv_num_a3 and uploaded_file is not None:
                url = "https://api-sandbox.cleartax.com/middle-east/ksa/einvoicing/v2/einvoices/embeddedpdf"
                headers = {"vat": vat_number, "x-cleartax-auth-token": auth_token}
                params = {
                    "invoiceNumber": inv_num_a3.strip(),
                    "invoiceType": inv_type_a3.strip(),
                    "issueDate": issue_date_a3,
                    "pdfTypeResponse": "PDF_FILE",
                    "vat": vat_number
                }
                
                # Construct dictionary for the replay modal (note: file payloads aren't fully replayable via JSON).
                request_details = {
                    "method": "POST",
                    "url": url,
                    "headers": headers,
                    "json": None,
                    "params": params
                }
                
                files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                
                qs = "&".join([f"{k}={v}" for k, v in params.items()])
                curl_command = f"curl --location --request POST '{url}?{qs}' \\\n"
                for k, v in headers.items(): curl_command += f"--header '{k}: {v}' \\\n"
                curl_command += f"--form 'file=@\"{uploaded_file.name}\"'"
                
                try:
                    with st.spinner("Generating embedded PDF..."):
                        resp = requests.post(url, headers=headers, params=params, files=files, timeout=20)
                        track_event("api_call_completed", {"region": "KSA", "flow": "AP", "status_code": resp.status_code, "execution_time": round(time.time() - start_time, 2)})
                        log_activity("KSA", "AP", "Get PDF/A-3", str(resp.status_code), curl_command, request_details)
                        
                        if resp.status_code == 200:
                            st.success("PDF/A-3 generated successfully!")
                            st.download_button("Download PDF/A-3", data=resp.content, file_name=f"{inv_num_a3}_A3.pdf", mime="application/pdf")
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
                    log_activity("KSA", "AP", "Get PDF/A-3", "ERROR", curl_command, request_details)
                    st.error(f"Error: {e}")
            else:
                st.warning("Please provide an Invoice Number and upload a PDF file.")

    with tab3:
        st.subheader("Send E-Invoice via Email")
        
        st.write("##### Document Details")
        col1, col2 = st.columns(2)
        email_inv_num = col1.text_input("Invoice Number", key="email_inv_num")
        email_inv_type = col2.text_input("Invoice Type", value="INV", key="email_inv_type")
        email_issue_date = col1.date_input("Issue Date", key="email_issue_date").strftime('%Y-%m-%d')
        
        st.write("---")
        st.write("##### Contact List")
        num_emails = st.number_input("How many emails?", min_value=1, max_value=10, value=1)
        
        contacts = []
        for i in range(int(num_emails)):
            c1, c2 = st.columns([3, 1])
            addr = c1.text_input(f"Email Address {i+1}", key=f"email_addr_{i}")
            rec_type = c2.selectbox(f"Type {i+1}", ["TO", "CC", "BCC", "REPLY TO"], key=f"email_type_{i}")
            
            if addr:
                contacts.append({"Email": addr.strip(), "EmailRecipientType": rec_type})

        url = "https://api-sandbox.cleartax.com/middle-east/ksa/einvoicing/v1/emails"
        headers = {"vat": vat_number, "x-cleartax-auth-token": auth_token, "Content-Type": "application/json"}
        
        payload = {
            "Attachments": {
                "documentDetails": [{
                    "IssueDate": email_issue_date,
                    "InvoiceNumber": email_inv_num.strip(),
                    "InvoiceType": email_inv_type.strip(),
                    "Vat": vat_number
                }],
                "documentType": "EINVOICE",
                "printTemplateId": "40"
            },
            "PreviewDetails": {
                "Template": {"Type": "INVOICE_GENERATED"},
                "CounterParties": [{"Contacts": contacts}]
            }
        }
        
        # Construct dictionary for the replay modal.
        request_details = {
            "method": "POST",
            "url": url,
            "headers": headers,
            "json": payload,
            "params": {}
        }
        
        preview_curl = generate_curl("POST", url, headers, payload)
        with st.expander("Preview Request cURL", expanded=False):
            st.code(preview_curl, language="bash")
                
        if st.button("Send Email", type="primary"):
            track_event("api_call_attempted", {"region": "KSA", "flow": "AP", "action": "send_email"})
            
            if email_inv_num and contacts:
                try:
                    with st.spinner("Dispatching emails..."):
                        resp = requests.post(url, headers=headers, json=payload, timeout=15)
                        log_activity("KSA", "AP", "Send Email", str(resp.status_code), preview_curl, request_details)
                        
                        if resp.status_code in [200, 202]:
                            st.success(f"Status: {resp.status_code}")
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
                    log_activity("KSA", "AP", "Send Email", "ERROR", preview_curl, request_details)
                    st.error(f"Error: {e}")
            else:
                st.warning("Please provide an Invoice Number and at least one valid email address.")
