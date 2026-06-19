import streamlit as st

def render_home_page():
    st.title("ClearTax France Hub")
    st.write("Configure your active session parameters for France (PPF Integration).")

    if "fr_auth_token" not in st.session_state:
        st.session_state["fr_auth_token"] = ""
    if "fr_siren" not in st.session_state:
        st.session_state["fr_siren"] = ""
    if "fr_siret" not in st.session_state:
        st.session_state["fr_siret"] = ""

    st.session_state["fr_auth_token"] = st.text_input("FR Auth Token", value=st.session_state["fr_auth_token"], type="password")
    st.session_state["fr_siren"] = st.text_input("SIREN (9-digit VAT)", value=st.session_state["fr_siren"], max_chars=9)
    st.session_state["fr_siret"] = st.text_input("SIRET (14-digit Optional)", value=st.session_state["fr_siret"], max_chars=14)

    if st.session_state["fr_auth_token"] and st.session_state["fr_siren"]:
        st.success("France session active. Navigate using the sidebar workflows.")
    else:
        st.warning("Please provide an Auth Token and your 9-digit SIREN.")