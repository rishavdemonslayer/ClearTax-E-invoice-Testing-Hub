import streamlit as st

st.set_page_config(page_title="ClearTax Invoice Hub", layout="wide")

# Hide Streamlit's native Cmd+C copy tooltips and overlays
st.markdown("""
    <style>
        div[data-testid="stTooltipContent"] {display: none !important;}
        .st-emotion-cache-11rso1p {display: none !important;} 
    </style>
""", unsafe_allow_html=True)

# Initialize default region
if "region" not in st.session_state:
    st.session_state["region"] = "UAE"

# Map clean backend values to beautiful frontend displays
region_display = {
    "FR": "🇫🇷 France",
    "UAE": "🇦🇪 UAE",
    "KSA": "🇸🇦 KSA"
}

# The selectbox shows the emojis, but saves ONLY "FR", "UAE", or "KSA" to session state
st.session_state["region"] = st.sidebar.selectbox(
    "Global Region Selector", 
    options=["FR", "UAE", "KSA"], 
    format_func=lambda x: region_display[x],
    index=["FR", "UAE", "KSA"].index(st.session_state["region"])
)

st.sidebar.markdown(f"**Active Environment:** Sandbox ({st.session_state['region']})")

# Routing the Home pages based on the clean region string
if st.session_state["region"] == "FR":
    from regions.fr.home import render_home_page
    render_home_page()
elif st.session_state["region"] == "UAE":
    from regions.uae.home import render_home_page
    render_home_page()
elif st.session_state["region"] == "KSA":
    from regions.ksa.home import render_home_page
    render_home_page()