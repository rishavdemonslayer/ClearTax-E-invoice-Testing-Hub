import streamlit as st
import json
import base64
from utils.db import init_db, register_user, verify_user

st.set_page_config(page_title="ClearTax Hub", layout="wide")

#Initialize the SQLite Database
init_db()

#Initialize Session States (Auth + Existing App States)
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
    st.session_state["user_id"] = None
    st.session_state["user_name"] = None
    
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

#Main Routing Logic
if not st.session_state["logged_in"]:
    st.title("ClearTax API Testing Hub")
    st.write("Please log in or register to continue.")
    
    tab_login, tab_register = st.tabs(["Login", "Register"])
    
    with tab_login:
        with st.form("login_form"):
            login_email = st.text_input("Email")
            login_password = st.text_input("Password", type="password")
            submit_login = st.form_submit_button("Login")
            
            if submit_login:
                user_id, user_name = verify_user(login_email, login_password)
                if user_id:
                    st.session_state["logged_in"] = True
                    st.session_state["user_id"] = user_id
                    st.session_state["user_name"] = user_name
                    st.success(f"Welcome back, {user_name}!")
                    st.rerun()
                else:
                    st.error("Invalid email or password.")
                    
    with tab_register:
        with st.form("register_form"):
            reg_name = st.text_input("Full Name")
            reg_email = st.text_input("Email")
            reg_password = st.text_input("Password", type="password")
            submit_register = st.form_submit_button("Register")
            
            if submit_register:
                if reg_name and reg_email and reg_password:
                    if register_user(reg_email, reg_name, reg_password):
                        st.success("Registration successful! You can now log in.")
                    else:
                        st.error("Email is already registered. Please log in.")
                else:
                    st.warning("Please fill out all fields to register.")

else:
    # Render Logout Button in Sidebar
    st.sidebar.markdown(f"👤 **Logged in as:** {st.session_state['user_name']}")
    if st.sidebar.button("Logout"):
        st.session_state["logged_in"] = False
        st.session_state["user_id"] = None
        st.session_state["user_name"] = None
        st.rerun()
        
    st.sidebar.markdown("---")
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

    #Dynamic Region Loading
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
    
    #Developer Utility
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
