import streamlit as st

def render_home_page():
    st.title("ClearTax UAE Hub")
    st.write("Configure your active session parameters for the United Arab Emirates.")

    if "uae_auth_token" not in st.session_state:
        st.session_state["uae_auth_token"] = ""
    if "uae_trn" not in st.session_state:
        st.session_state["uae_trn"] = ""
    if "uae_branch" not in st.session_state:
        st.session_state["uae_branch"] = ""

    st.session_state["uae_auth_token"] = st.text_input("UAE Auth Token", value=st.session_state["uae_auth_token"], type="password")
    st.session_state["uae_trn"] = st.text_input("UAE TRN Number", value=st.session_state["uae_trn"])
    st.session_state["uae_branch"] = st.text_input("UAE Branch (Optional)", value=st.session_state["uae_branch"])

    if st.session_state["uae_auth_token"] and st.session_state["uae_trn"]:
        st.success("UAE session active. Navigate using the sidebar workflows.")
    else:
        st.warning("Please provide an Auth Token and TRN.")