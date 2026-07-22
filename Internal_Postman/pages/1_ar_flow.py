import streamlit as st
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
    



