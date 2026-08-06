import streamlit as st

if not st.session_state.get("logged_in"):
    st.error("Access denied. Please log in from the main page.")
    st.stop()

st.set_page_config(page_title="Auxiliary Flow", layout="wide")

if "region" not in st.session_state:
    st.session_state["region"] = "UAE"

if st.session_state["region"] == "FR":
    from regions.fr.aux import render_aux_page
    render_aux_page()
elif st.session_state["region"] == "UAE":
    from regions.uae.aux import render_aux_page
    render_aux_page()
elif st.session_state["region"] == "KSA":
    from regions.ksa.aux import render_aux_page
    render_aux_page()
    
