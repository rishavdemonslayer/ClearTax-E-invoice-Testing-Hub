import streamlit as st

if not st.session_state.get("logged_in"):
    st.error("Access denied. Please log in from the main page.")
    st.stop()
if "region" not in st.session_state:
    st.warning("Please go to Home and select a region.")
    st.stop()

if st.session_state["region"] == "UAE":
    from regions.uae.ar import render_ar_page
    render_ar_page()
elif st.session_state["region"] == "KSA":
    from regions.ksa.ar import render_ar_page
    render_ar_page()
elif st.session_state["region"] == "FR":
    from regions.fr.ar import render_ar_page
    render_ar_page()
    



