import streamlit as st

if "region" not in st.session_state:
    st.warning("Please go to Home and select a region.")
    st.stop()

if st.session_state["region"] == "UAE":
    from regions.uae.ap import render_ap_page
    render_ap_page()
elif st.session_state["region"] == "KSA":
    from regions.ksa.ap import render_ap_page
    render_ap_page()
elif st.session_state["region"] == "FR":
    from regions.fr.ap import render_ap_page
    render_ap_page()