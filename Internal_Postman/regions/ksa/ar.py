import streamlit as st
import requests
import json
import time
from utils.tracker import track_event
from utils.helpers import generate_curl, log_activity
from utils.templates import AR_TEMPLATES

def render_ar_page():
    if not st.session_state.get("ksa_auth_token") or not st.session_state.get("ksa_vat"):
        st.warning("Please configure your KSA credentials on the Home page.")
        st.stop()

    auth_token = st.session_state["ksa_auth_token"]
    vat_number = st.session_state["ksa_vat"]
    branch = st.session_state.get("ksa_branch", "")

    st.header("AR Flow (KSA ZATCA)")
    tab1, tab2, tab3 = st.tabs(["1. Generate & Check Status", "2. Get Invoices in Bulk", "3. Generate via XML"])

    with tab1:
        st.subheader("Generate E-Invoice")
        
        # Parse and load standard AR templates.
        REGION = "KSA"
        if f"{REGION}_ar_payload" not in st.session_state:
            st.session_state[f"{REGION}_ar_payload"] = AR_TEMPLATES[REGION]["Custom / Blank"]

        def load_ar_template():
            selected = st.session_state[f"{REGION}_template_dropdown"]
            if "───" not in selected:
                raw_payload = AR_TEMPLATES[REGION][selected]
                try:
                    parsed_json = json.loads(raw_payload)
                    pretty_payload = json.dumps(parsed_json, indent=4)
                    st.session_state[f"{REGION}_ar_payload"] = pretty_payload
                except json.JSONDecodeError:
                    st.session_state[f"{REGION}_ar_payload"] = raw_payload

        st.selectbox(
            "Load Sample Payload",
            options=list(AR_TEMPLATES[REGION].keys()),
            key=f"{REGION}_template_dropdown",
            on_change=load_ar_template
        )

        json_input = st.text_area("Invoice JSON", height=300, key=f"{REGION}_ar_payload")
        
        call_type = st.radio("API Method", ["Synchronous", "Asynchronous"])
        base_url = "https://api-sandbox.cleartax.com/middle-east/ksa/einvoicing/v2/einvoices/generate"
        url = f"{base_url}/async" if call_type == "Asynchronous" else base_url
        
        headers = {
            "vat": vat_number, 
            "x-cleartax-auth-token": auth_token, 
            "branch": branch, 
            "Content-Type": "application/json"
        }

        try:
            invoice_data = json.loads(json_input)
            
            # Construct dictionary for the replay modal.
            request_details = {
                "method": "POST",
                "url": url,
                "headers": headers,
                "json": invoice_data,
                "params": {}
            }
            
            preview_curl = generate_curl("POST", url, headers, invoice_data)
            with st.expander("Preview Request cURL", expanded=False):
                st.code(preview_curl, language="bash")
        except json.JSONDecodeError:
            st.info("Paste valid JSON to preview cURL.")
            invoice_data = None
            request_details = None

        if st.button("Generate Invoice", type="primary"):
            if not invoice_data:
                st.error("Invalid JSON payload.")
                return

            track_event("api_call_attempted", {"region": "KSA", "flow": "AR", "action": "generate_invoice", "call_type": call_type})
            start_time = time.time()
            
            try:
                with st.spinner("Sending to ClearTax KSA..."):
                    resp = requests.post(url, headers=headers, json=invoice_data, timeout=15)
                    exec_time = round(time.time() - start_time, 2)
                    
                    track_event("api_call_completed", {"region": "KSA", "flow": "AR", "status_code": resp.status_code, "execution_time": exec_time})
                    log_activity("KSA", "AR", "Generate Invoice", str(resp.status_code), preview_curl, request_details)
                    st.success(f"Generate API Status: {resp.status_code}")
                    
                    try:
                        resp_data = resp.json()
                        with st.expander("View Generate Response", expanded=True):
                            st.json(resp_data)
                            
                        unique_id = resp_data.get("UniqueId")
                        inv_number = resp_data.get("InvoiceNumber")
                        inv_type = resp_data.get("InvoiceType")
                        issue_date = resp_data.get("IssueDate")
                        
                        if unique_id and inv_number:
                            st.info(f"Invoice {inv_number} generated successfully! Waiting 3 seconds to fetch status...")
                            time.sleep(3)
                            
                            with st.spinner("Fetching invoice status..."):
                                status_url = "https://api-sandbox.cleartax.com/middle-east/ksa/einvoicing/v2/einvoices/data"
                                status_params = {
                                    "uniqueId": unique_id,
                                    "invoiceNumber": inv_number,
                                    "invoiceType": inv_type,
                                    "issueDate": issue_date,
                                    "vat": vat_number
                                }
                                
                                # Construct dictionary for the status check replay modal.
                                status_request_details = {
                                    "method": "GET",
                                    "url": status_url,
                                    "headers": headers,
                                    "json": None,
                                    "params": status_params
                                }
                                
                                qs = "&".join([f"{k}={v}" for k, v in status_params.items()])
                                status_curl = generate_curl("GET", f"{status_url}?{qs}", headers)
                                
                                status_resp = requests.get(status_url, headers=headers, params=status_params, timeout=15)
                                log_activity("KSA", "AR", "Auto-Check Status", str(status_resp.status_code), status_curl, status_request_details)
                                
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
                track_event("api_call_error", {"region": "KSA", "flow": "AR", "error_type": str(type(e).__name__)})
                log_activity("KSA", "AR", "Generate Invoice", "ERROR", preview_curl, request_details)
                st.error(f"Error: {e}")

    with tab2:
        st.subheader("Get Bulk Invoices")
        col1, col2, col3 = st.columns(3)
        bulk_inv_num = col1.text_input("Invoice Number (Optional)")
        bulk_inv_type = col2.text_input("Invoice Type (e.g., INV)")
        bulk_issue_date = col3.date_input("Issue Date").strftime('%Y-%m-%d')
        unique_ids_input = st.text_area("Enter Unique IDs (Separate multiple IDs with a comma)")
        
        if st.button("Fetch Bulk Data"):
            track_event("api_call_attempted", {"region": "KSA", "flow": "AR", "action": "get_bulk"})
            start_time = time.time()
            invoices_array = []
            
            if bulk_inv_num and bulk_inv_type:
                invoices_array.append({
                    "invoiceNumber": bulk_inv_num.strip(),
                    "invoiceType": bulk_inv_type.strip(),
                    "issueDate": bulk_issue_date,
                    "vat": vat_number
                })
                
            if unique_ids_input:
                uids = [uid.strip() for uid in unique_ids_input.split(',') if uid.strip()]
                for uid in uids: invoices_array.append({"uniqueId": uid})
                    
            payload = {"Invoices": invoices_array}
            
            if not invoices_array:
                st.warning("Please provide either an Invoice Number/Type OR at least one Unique ID.")
            else:
                url = "https://api-sandbox.cleartax.com/middle-east/ksa/einvoicing/v3/einvoices/get-bulk"
                headers = {"vat": vat_number, "x-cleartax-auth-token": auth_token, "Content-Type": "application/json"}
                
                # Construct dictionary for the replay modal.
                request_details = {
                    "method": "POST",
                    "url": url,
                    "headers": headers,
                    "json": payload,
                    "params": {}
                }
                
                bulk_curl = generate_curl("POST", url, headers, payload)
                
                try:
                    with st.spinner("Fetching bulk data..."):
                        resp = requests.post(url, headers=headers, json=payload, timeout=15)
                        track_event("api_call_completed", {"region": "KSA", "flow": "AR", "status_code": resp.status_code, "execution_time": round(time.time() - start_time, 2)})
                        log_activity("KSA", "AR", "Get Bulk", str(resp.status_code), bulk_curl, request_details)
                        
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
                                    st.code(bulk_curl, language="bash")
                except Exception as e:
                    log_activity("KSA", "AR", "Get Bulk", "ERROR", bulk_curl, request_details)
                    st.error(f"Error: {e}")

    with tab3:
        st.subheader("Generate E-Invoice via XML")
        device_id = st.text_input("Device ID", value="d0752a22-d6fa-4081-9621-b8bfbb783bda")
        uploaded_file = st.file_uploader("Select a file", type=["txt", "xml"], accept_multiple_files=False)
        
        if st.button("Upload and Generate", type="primary"):
            track_event("api_call_attempted", {"region": "KSA", "flow": "AR", "action": "generate_xml"})
            start_time = time.time()
            
            if uploaded_file is not None and device_id:
                try:
                    url = "https://api-sandbox.cleartax.com/middle-east/ksa/einvoicing/v2/einvoices/generate-with-file"
                    headers = {
                        "vat": vat_number,
                        "x-cleartax-auth-token": auth_token,
                        "device-id": device_id.strip()
                    }
                    
                    # Construct dictionary for the replay modal.
                    request_details = {
                        "method": "POST",
                        "url": url,
                        "headers": headers,
                        "json": None,
                        "params": {}
                    }
                    
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/xml")}
                    
                    xml_curl = f"curl --location --request POST '{url}' \\\n"
                    for k, v in headers.items(): xml_curl += f"--header '{k}: {v}' \\\n"
                    xml_curl += f"--form 'file=@\"{uploaded_file.name}\"'"
                    
                    with st.spinner("Uploading file..."):
                        resp = requests.post(url, headers=headers, files=files, timeout=15)
                        exec_time = round(time.time() - start_time, 2)
                        
                        track_event("api_call_completed", {"region": "KSA", "flow": "AR", "status_code": resp.status_code, "execution_time": exec_time})
                        log_activity("KSA", "AR", "Generate via XML", str(resp.status_code), xml_curl, request_details)
                        
                        st.success(f"Status: {resp.status_code}")
                        
                        if resp.status_code in [200, 202]:
                            with st.expander("View Response", expanded=True):
                                try:
                                    st.json(resp.json())
                                except ValueError:
                                    st.write(resp.text)
                        else:
                            colA, colB = st.columns(2)
                            with colA:
                                with st.expander("View Response", expanded=True):
                                    try:
                                        st.json(resp.json())
                                    except ValueError:
                                        st.write(resp.text)
                            with colB:
                                with st.expander("Failed: Copy Executed cURL", expanded=True):
                                    st.code(xml_curl, language="bash")
                                
                except Exception as e:
                    track_event("api_call_error", {"region": "KSA", "flow": "AR", "error_type": str(type(e).__name__)})
                    log_activity("KSA", "AR", "Generate via XML", "ERROR", xml_curl, request_details)
                    st.error(f"Error: {e}")
            else:
                st.warning("Please provide both a Device ID and a valid file.")
