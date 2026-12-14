import streamlit as st

if not st.session_state.get("logged_in"):
    st.error("Access denied. Please log in from the main page.")
    st.stop()

from regions.uae.flooder import render_flooder_page
render_flooder_page()
