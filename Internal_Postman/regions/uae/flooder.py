import streamlit as st
import requests
import json
import base64
import time
import uuid
import pandas as pd
from datetime import datetime
from utils.templates import AR_TEMPLATES
from utils.helpers import log_activity

BASE_URL = "https://api-sandbox.mea.cleartax.com/einvoice/v1/documents"
PARAMS = {"einvoice-type": "SALES"}
PEPPOL_SCHEME = "0235"
SEND_ROUNDS = 2
STATUS_WAIT_SECONDS = 5
LOG_KEY = "uae_flood_log"

ISSUE_DATE_FORMAT = "%Y-%m-%d"
EXCLUDED_KEYWORDS = ("self billed", "self-billed", "selfbilled")


def _flood_templates():
    # display name -> (short code for invoice id, UAE template key)
    templates = {}
    for i, key in enumerate(AR_TEMPLATES["UAE"]):
        name = key.split(". ", 1)[-1]
        if key == "Custom / Blank" or any(word in key.lower() for word in EXCLUDED_KEYWORDS):
            continue
        number = key.split(".", 1)[0]
        code = f"S{int(number):02d}" if number.isdigit() else f"S{i:02d}"
        templates[name] = (code, key)
    return templates


FLOOD_TEMPLATES = _flood_templates()


def _set_tax_company_id(party, value):
    schemes = party.get("partyTaxScheme") or []
    if schemes:
        schemes[0]["companyID"] = value
    else:
        schemes.append({"companyID": value, "taxScheme": {"id": {"value": "VAT"}}})
    party["partyTaxScheme"] = schemes


def _set_party_identifier(party, value):
    ids = party.get("partyIdentification") or []
    if ids:
        ids[0].setdefault("id", {})["value"] = value
    else:
        ids.append({"id": {"value": value}})
    party["partyIdentification"] = ids


def build_invoice(template_key, buyer, seller, invoice_id, issue_date=None):
    doc = json.loads(AR_TEMPLATES["UAE"][template_key])
    doc["id"] = invoice_id
    doc["issueDate"] = issue_date or datetime.now().strftime(ISSUE_DATE_FORMAT)
    if "uuid" in doc:
        doc["uuid"] = str(uuid.uuid4())

    supplier = doc.setdefault("accountingSupplierParty", {}).setdefault("party", {})
    supplier["endPointID"] = {"schemeID": PEPPOL_SCHEME, "value": seller["peppol"]}
    if seller["trn"]:
        _set_tax_company_id(supplier, seller["trn"])

    customer = doc.setdefault("accountingCustomerParty", {}).setdefault("party", {})
    customer["endPointID"] = {"schemeID": PEPPOL_SCHEME, "value": buyer["peppol"]}
    if buyer["trn"]:
        _set_tax_company_id(customer, buyer["trn"])
    if buyer["identifier"]:
        _set_party_identifier(customer, buyer["identifier"])
    return doc


def to_b64(data):
    return base64.b64encode(json.dumps(data).encode("utf-8")).decode("utf-8")


def build_headers(auth_token, seller_peppol):
    return {
        "x-cleartax-auth-token": auth_token,
        "x-clear-country-code": "ae",
        "Content-Type": "application/json",
        "x-clear-tin": seller_peppol,
    }


def _qs(url):
    return url + "?" + "&".join(f"{k}={v}" for k, v in PARAMS.items())


def post_curl(url, headers, body):
    lines = [f"curl --location '{_qs(url)}'"]
    lines += [f"--header '{k}: {v}'" for k, v in headers.items()]
    body_str = json.dumps(body, indent=4).replace("'", "'\\''")
    lines.append(f"--data '{body_str}'")
    return " \\\n".join(lines)


def get_curl(url, headers):
    lines = [f"curl --location --globoff '{_qs(url)}'"]
    lines += [f"--header '{k}: {v}'" for k, v in headers.items()]
    return " \\\n".join(lines)


def _find_key(data, names):
    names = {n.lower() for n in names}
    if isinstance(data, dict):
        for k, v in data.items():
            if k.lower() in names and v not in (None, "", [], {}):
                return v
        for v in data.values():
            found = _find_key(v, names)
            if found is not None:
                return found
    elif isinstance(data, list):
        for item in data:
            found = _find_key(item, names)
            if found is not None:
                return found
    return None


def _parse(resp):
    try:
        return resp.json()
    except ValueError:
        return {"raw": resp.text}


def send_document(row, invoice, headers):
    body = {
        "documents": [{
            "documentData": to_b64(invoice),
            "documentFormat": "JSON",
            "customFields": {"Internal Number": f"INT-{row['Invoice ID']}"},
        }],
        "schema": "CLEAR_UNIFIED_SCHEMA",
    }
    url = f"{BASE_URL}/send"
    row["POST cURL"] = post_curl(url, headers, body)
    details = {"method": "POST", "url": url, "headers": headers, "json": body, "params": PARAMS}
    try:
        resp = requests.post(url, headers=headers, params=PARAMS, json=body, timeout=30)
        data = _parse(resp)
        row["POST HTTP"] = str(resp.status_code)
        row["POST Response"] = json.dumps(data, indent=2)
        row["Document ID"] = _find_key(data, ["documentId"]) or ""
    except Exception as e:
        row["POST HTTP"] = "ERROR"
        row["POST Response"] = str(e)
    log_activity("UAE", "Flooder", f"Send {row['Document Type']}", row["POST HTTP"], row["POST cURL"], details)


def fetch_status(row, headers):
    if not row.get("Document ID"):
        return
    url = f"{BASE_URL}/{row['Document ID']}/status"
    row["GET cURL"] = get_curl(url, headers)
    details = {"method": "GET", "url": url, "headers": headers, "json": None, "params": PARAMS}
    try:
        resp = requests.get(url, headers=headers, params=PARAMS, timeout=30)
        data = _parse(resp)
        row["GET HTTP"] = str(resp.status_code)
        row["GET Response"] = json.dumps(data, indent=2)
        status = _find_key(data, ["documentStatus", "status"])
        row["Status"] = status if isinstance(status, str) else json.dumps(status) if status else ""
    except Exception as e:
        row["GET HTTP"] = "ERROR"
        row["GET Response"] = str(e)
    log_activity("UAE", "Flooder", "Check Status", row["GET HTTP"], row["GET cURL"], details)


def new_row(run_id, round_no, doc_type, invoice_id):
    return {
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Run": run_id,
        "Round": round_no,
        "Document Type": doc_type,
        "Invoice ID": invoice_id,
        "POST HTTP": "",
        "Document ID": "",
        "GET HTTP": "",
        "Status": "",
        "POST cURL": "",
        "POST Response": "",
        "GET cURL": "",
        "GET Response": "",
    }


def run_flood(buyer, seller, auth_token):
    headers = build_headers(auth_token, seller["peppol"])
    now = datetime.now()
    run_id = now.strftime("%y%m%d%H%M%S")
    issue_date = now.strftime(ISSUE_DATE_FORMAT)
    total = SEND_ROUNDS * len(FLOOD_TEMPLATES)
    rows = []
    bar = st.progress(0, text="Sending documents...")

    for round_no in range(1, SEND_ROUNDS + 1):
        for doc_type, (code, template_key) in FLOOD_TEMPLATES.items():
            invoice_id = f"FLD-{code}-{run_id}-{round_no}"
            row = new_row(run_id, round_no, doc_type, invoice_id)
            invoice = build_invoice(template_key, buyer, seller, invoice_id, issue_date)
            send_document(row, invoice, headers)
            rows.append(row)
            bar.progress(len(rows) / total, text=f"Sent {len(rows)}/{total}: {invoice_id}")

    bar.progress(1.0, text=f"Waiting {STATUS_WAIT_SECONDS}s before fetching statuses...")
    time.sleep(STATUS_WAIT_SECONDS)
    for i, row in enumerate(rows, 1):
        bar.progress(i / total, text=f"Fetching status {i}/{total}")
        fetch_status(row, headers)
    bar.empty()

    st.session_state[LOG_KEY] = rows + st.session_state[LOG_KEY]
    return rows


def render_log():
    rows = st.session_state[LOG_KEY]
    st.subheader("Flood Log")
    if not rows:
        st.info("No documents sent yet.")
        return

    col1, col2, _ = st.columns([1, 1, 4])
    if col1.button("Refresh Statuses"):
        token = st.session_state.get("uae_flood_token", "")
        seller_peppol = st.session_state.get("uae_flood_seller_peppol", "").strip()
        if not token or not seller_peppol:
            st.warning("Auth token and Seller Peppol ID are needed to refresh statuses.")
        else:
            headers = build_headers(token, seller_peppol)
            with st.spinner("Refreshing statuses..."):
                for row in rows:
                    fetch_status(row, headers)
            st.rerun()
    if col2.button("Clear Log"):
        st.session_state[LOG_KEY] = []
        st.rerun()

    st.dataframe(pd.DataFrame(rows), hide_index=True)

    st.markdown("##### Request and response details")
    for row in rows:
        label = f"{row['Invoice ID']} | {row['Document Type']} | POST {row['POST HTTP'] or '-'} | GET {row['GET HTTP'] or '-'} | {row['Status'] or 'no status'}"
        with st.expander(label):
            left, right = st.columns(2)
            with left:
                st.markdown("**POST cURL**")
                st.code(row["POST cURL"], language="bash")
                st.markdown("**POST Response**")
                st.code(row["POST Response"] or "-", language="json")
            with right:
                st.markdown("**GET cURL**")
                st.code(row["GET cURL"] or "No Document ID returned, status not fetched.", language="bash")
                st.markdown("**GET Response**")
                st.code(row["GET Response"] or "-", language="json")


def render_flooder_page():
    if LOG_KEY not in st.session_state:
        st.session_state[LOG_KEY] = []
    if "uae_flood_token" not in st.session_state:
        st.session_state["uae_flood_token"] = st.session_state.get("uae_auth_token", "")

    st.header("Flooder (UAE)")
    st.caption(
        f"Sends all {len(FLOOD_TEMPLATES)} UAE samples except self billed ones, {SEND_ROUNDS} times each, "
        f"with a new invoice id every time and issueDate set to today ({datetime.now().strftime(ISSUE_DATE_FORMAT)}). "
        f"Peppol scheme is always {PEPPOL_SCHEME}."
    )
    with st.expander(f"Samples included ({len(FLOOD_TEMPLATES)})"):
        st.write(", ".join(FLOOD_TEMPLATES.keys()))

    st.text_input("x-cleartax-auth-token", type="password", key="uae_flood_token")

    col_s, col_b = st.columns(2)
    with col_s:
        st.subheader("Seller")
        st.text_input("Seller Peppol ID *", key="uae_flood_seller_peppol", help="accountingSupplierParty.party.endPointID.value, also sent as x-clear-tin")
        st.text_input("Seller TRN (recommended)", key="uae_flood_seller_trn", help="accountingSupplierParty.party.partyTaxScheme.companyID")
    with col_b:
        st.subheader("Buyer")
        st.text_input("Buyer Peppol ID *", key="uae_flood_buyer_peppol", help="accountingCustomerParty.party.endPointID.value")
        st.text_input("Buyer TRN (optional)", key="uae_flood_buyer_trn", help="accountingCustomerParty.party.partyTaxScheme.companyID")
        st.text_input("Buyer Identifier (optional)", key="uae_flood_buyer_identifier", help="accountingCustomerParty.party.partyIdentification.id.value")

    seller = {
        "peppol": st.session_state["uae_flood_seller_peppol"].strip(),
        "trn": st.session_state["uae_flood_seller_trn"].strip(),
    }
    buyer = {
        "peppol": st.session_state["uae_flood_buyer_peppol"].strip(),
        "trn": st.session_state["uae_flood_buyer_trn"].strip(),
        "identifier": st.session_state["uae_flood_buyer_identifier"].strip(),
    }
    token = st.session_state["uae_flood_token"].strip()

    if not seller["trn"]:
        st.caption("Seller TRN is empty, so the sample's seller TRN is kept and may not match your Peppol ID.")

    with st.expander("Preview modified JSON"):
        preview_name = st.selectbox("Sample", list(FLOOD_TEMPLATES.keys()), key="uae_flood_preview")
        if seller["peppol"] and buyer["peppol"]:
            code, key = FLOOD_TEMPLATES[preview_name]
            st.json(build_invoice(key, buyer, seller, f"FLD-{code}-PREVIEW"))
        else:
            st.info("Enter Seller and Buyer Peppol IDs to preview.")

    total = SEND_ROUNDS * len(FLOOD_TEMPLATES)
    if st.button(f"Flood {total} Documents", type="primary"):
        missing = [name for name, val in [("Auth token", token), ("Seller Peppol ID", seller["peppol"]), ("Buyer Peppol ID", buyer["peppol"])] if not val]
        if missing:
            st.error("Missing: " + ", ".join(missing))
        else:
            rows = run_flood(buyer, seller, token)
            ok = sum(1 for r in rows if r["Document ID"])
            st.success(f"Done. {ok}/{len(rows)} documents returned a Document ID.")

    st.markdown("---")
    render_log()
