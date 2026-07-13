import streamlit as st
import json
import base64

st.set_page_config(page_title="ClearTax Hub", layout="wide")

if "session_log" not in st.session_state:
    st.session_state["session_log"] = []
if "region" not in st.session_state:
    st.session_state["region"] = "UAE"

st.markdown("""
    <style>
        div[data-testid="stTooltipContent"] { display: none !important; }
        div[data-testid="stTooltipHoverTarget"] { pointer-events: none !important; }
        div[data-testid="stToast"] { display: none !important; }
    </style>
""", unsafe_allow_html=True)

st.sidebar.markdown("### Region Settings")
st.session_state["region"] = st.sidebar.selectbox(
    "Select Region", 
    options=["FR", "UAE", "KSA"], 
    index=["FR", "UAE", "KSA"].index(st.session_state["region"]),
    label_visibility="collapsed"
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Configuration")
uploaded_file = st.sidebar.file_uploader("Upload Credentials", type=["json"])
if uploaded_file is not None:
    try:
        creds = json.load(uploaded_file)
        for k, v in creds.items():
            st.session_state[k] = v
        st.sidebar.success("Credentials loaded")
    except Exception:
        st.sidebar.error("Invalid JSON file")

st.sidebar.markdown("---")
st.sidebar.markdown("### Session History")
if st.session_state["session_log"]:
    for log in reversed(st.session_state["session_log"]):
        with st.sidebar.expander(f"{log['Time']} | {log['Region']} {log['Flow']} | {log['Status']}"):
            st.markdown(f"**Action:** {log['Action']}")
            st.code(log['cURL'], language="bash")
    
    if st.sidebar.button("Clear History", use_container_width=True):
        st.session_state["session_log"] = []
        st.rerun()
else:
    st.sidebar.info("No activity recorded.")

if st.session_state["region"] == "FR":
    from regions.fr.home import render_home_page
    render_home_page()
elif st.session_state["region"] == "UAE":
    from regions.uae.home import render_home_page
    render_home_page()
elif st.session_state["region"] == "KSA":
    from regions.ksa.home import render_home_page
    render_home_page()

st.markdown("---")
with st.expander("Developer Utility: JSON <> Base64"):
    mode = st.radio("Mode", ["JSON to Base64", "Base64 to JSON"], horizontal=True, label_visibility="collapsed")
    if mode == "JSON to Base64":
        json_str = st.text_area("Input Raw JSON", height=150)
        if st.button("Convert to Base64"):
            if json_str:
                try:
                    parsed = json.loads(json_str)
                    b64_encoded = base64.b64encode(json.dumps(parsed).encode('utf-8')).decode('utf-8')
                    st.code(b64_encoded, language="text")
                except Exception as e:
                    st.error(f"Error: {e}")
    else:
        b64_str = st.text_area("Input Base64 String", height=150)
        if st.button("Convert to JSON"):
            if b64_str:
                try:
                    decoded_bytes = base64.b64decode(b64_str.strip())
                    parsed_json = json.loads(decoded_bytes.decode('utf-8'))
                    st.json(parsed_json)
                except Exception as e:
                    st.error(f"Error: {e}")
