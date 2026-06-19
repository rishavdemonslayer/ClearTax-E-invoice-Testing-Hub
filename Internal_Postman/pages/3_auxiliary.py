import streamlit as st

if "region" not in st.session_state:
    st.warning("Please go to Home and select a region.")
    st.stop()

if st.session_state["region"] == "UAE":
    from regions.uae.aux import render_aux_page
    render_aux_page()
elif st.session_state["region"] == "KSA":
    from regions.ksa.aux import render_aux_page
    render_aux_page()
elif st.session_state["region"] == "FR":
    from regions.fr.aux import render_aux_page
    render_aux_page()