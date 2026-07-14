import streamlit as st
import requests
import pandas as pd
from utils.tracker import track_event
from utils.helpers import generate_curl, log_activity

REFUSE_CODES = ["MONTANTTOTAL_ERR", "CALCUL_ERR", "TX_TVA_ERR", "PU_ERR", "REM_ERR", "CMD_ERR", "QTE_ERR", "ART_ERR", "QUALITE_ERR", "LIVR_INCOMP", "REF_CT_ABSENT", "REF_ERR", "SIRET_ERR", "COORD_BANC_ERR", "CODE_ROUTAGE_ERR", "ADR_ERR", "NON_CONFORME", "MODPAI_ERR", "DEST_ERR", "EMMET_INC", "TRANSAC_INC", "CONTRAT_TERM", "DOUBLON", "DOUBLE_FACT"]
DISPUTE_CODES = [c for c in REFUSE_CODES if c != "COORD_BANC_ERR"] + ["AUTRE"]
SUSPEND_CODES = ["JUSTIF_ABS", "MONTANTTOTAL_ERR", "CMD_ERR", "REF_CT_ABSENT"]

def get_fr_headers(einvoice_type):
    headers = {
        "x-clear-country-code": "fr",
        "x-cleartax-auth-token": st.session_state["fr_auth_token"],
        "x-clear-siren": st.session_state["fr_siren"],
        "einvoice-type": einvoice_type,
        "Content-Type": "application/json"
    }
    if st.session_state.get("fr_siret"):
        headers["x-clear-siret"] = st.session_state["fr_siret"]
    return headers

def render_aux_page():
    if not st.session_state.get("fr_auth_token") or not st.session_state.get("fr_siren"):
        st.warning("Please configure your France credentials on the Home page.")
        st.stop()

    st.header("Lifecycle Actions (France)")
    st.write("Perform PPF lifecycle actions on your invoices asynchronously.")

    col1, col2 = st.columns(2)
    doc_id = col1.text_input("Document ID")
    inv_type = col2.selectbox("Invoice Type", ["PURCHASE", "SALES"])
    
    action_options = ["ACKNOWLEDGE", "APPROVE", "DISPUTE", "SUSPEND", "REFUSE"] if inv_type == "PURCHASE" else ["COMPLETE", "CONFIRM_PAYMENT"]
    action_type = st.selectbox("Action Type", action_options)
    
    st.markdown("---")
    
    reason_codes = []
    comment = ""
    vat_split_data = []

    if action_type in ["DISPUTE", "SUSPEND", "REFUSE"]:
        options = REFUSE_CODES if action_type == "REFUSE" else (DISPUTE_CODES if action_type == "DISPUTE" else SUSPEND_CODES)
        reason_codes = st.multiselect("Reason Codes (Required)", options)
        comment = st.text_area("Comment" + (" (Required)" if action_type in ["SUSPEND", "REFUSE"] else " (Optional)"))
        
    elif action_type == "CONFIRM_PAYMENT":
        st.write("##### VAT Rate Split (BT-8)")
        df = pd.DataFrame([{"rate": 20.0, "amountCollectedIncludingVat": 0.0}])
        edited_df = st.data_editor(df, num_rows="dynamic", use_container_width=True)
        vat_split_data = edited_df.to_dict('records')

    action_data = {}
    if action_type in ["DISPUTE", "SUSPEND", "REFUSE"]:
        action_data["reasonCodes"] = reason_codes
        if comment: action_data["comment"] = comment.strip()
    elif action_type == "CONFIRM_PAYMENT":
        action_data["vatRateSplit"] = vat_split_data

    payload = {
        "documentId": doc_id.strip() if doc_id else "",
        "actionType": action_type,
        "actionData": action_data
    }

    url = "https://api-sandbox.fr.cleartax.com/einvoice/v1/action"
    headers = get_fr_headers(inv_type)
    
    preview_curl = generate_curl("POST", f"{url}?einvoice-type={inv_type}", headers, payload)
    
    with st.expander("Preview Request cURL", expanded=False):
        st.code(preview_curl, language="bash")

    if st.button("Submit Action", type="primary"):
        track_event("api_call_attempted", {"region": "FR", "flow": "LIFECYCLE", "action": action_type})
        
        if not doc_id:
            st.error("Document ID is required.")
            st.stop()
            
        if action_type in ["DISPUTE", "SUSPEND", "REFUSE"]:
            if not reason_codes:
                st.warning("At least one Reason Code is required.")
                st.stop()
            if action_type in ["SUSPEND", "REFUSE"] and not comment.strip():
                st.warning("Comment is mandatory for Suspend and Refuse actions.")
                st.stop()

        try:
            with st.spinner("Processing action..."):
                resp = requests.post(url, headers=headers, params={"einvoice-type": inv_type}, json=payload, timeout=15)
                log_activity("FR", "LIFECYCLE", f"Action: {action_type}", str(resp.status_code), preview_curl)
                
                if str(resp.status_code).startswith("2"):
                    st.success(f"Status: {resp.status_code}")
                    with st.expander("View Response", expanded=True):
                        try: st.json(resp.json())
                        except: st.write(resp.text)
                else:
                    st.error(f"Failed. Status: {resp.status_code}")
                    colA, colB = st.columns(2)
                    with colA:
                        with st.expander("View Response", expanded=True):
                            try: st.json(resp.json())
                            except: st.write(resp.text)
                    with colB:
                        with st.expander("Failed: Copy Executed cURL", expanded=True):
                            st.code(preview_curl, language="bash")
                            
        except Exception as e:
            log_activity("FR", "LIFECYCLE", f"Action: {action_type}", "ERROR", preview_curl)
            st.error(f"Error: {e}")
