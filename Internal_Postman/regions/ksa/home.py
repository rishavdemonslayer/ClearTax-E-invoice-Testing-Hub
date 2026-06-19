import streamlit as st

def render_home_page():
    st.title("ClearTax KSA ZATCA Hub")
    st.write("Configure your active session parameters for the Kingdom of Saudi Arabia.")

    if "ksa_auth_token" not in st.session_state:
        st.session_state["ksa_auth_token"] = ""
    if "ksa_vat" not in st.session_state:
        st.session_state["ksa_vat"] = ""
    if "ksa_client_secret" not in st.session_state:
        st.session_state["ksa_client_secret"] = ""
    if "ksa_branch" not in st.session_state:
        st.session_state["ksa_branch"] = ""

    st.session_state["ksa_auth_token"] = st.text_input("KSA Auth Token", value=st.session_state["ksa_auth_token"], type="password")
    st.session_state["ksa_vat"] = st.text_input("KSA VAT Number (15 digits)", value=st.session_state["ksa_vat"])
    st.session_state["ksa_client_secret"] = st.text_input("KSA Client Secret", value=st.session_state["ksa_client_secret"], type="password")
    st.session_state["ksa_branch"] = st.text_input("KSA Branch Name (Optional)", value=st.session_state["ksa_branch"])

    if st.session_state["ksa_auth_token"] and st.session_state["ksa_vat"]:
        st.success("KSA session active. Navigate using the sidebar workflows.")
    else:
        st.warning("Please provide an Auth Token and your 15-digit KSA VAT number.")