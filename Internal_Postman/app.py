import streamlit as st
import json
import base64

st.set_page_config(page_title="ClearTax Invoice Hub", layout="wide")
st.markdown("""
    <style>
        /* 1. Hides the "Press Cmd+C to copy" tooltips */
        div[data-testid="stTooltipContent"] { display: none !important; }
        
        /* 2. Disables the hover target that triggers the tooltip */
        div[data-testid="stTooltipHoverTarget"] { pointer-events: none !important; }
        
        /* 3. Hides the "Copied to clipboard!" toast popups at the bottom right */
        div[data-testid="stToast"] { display: none !important; }
        
        /* 4. Hides the tiny element toolbars (copy buttons) that appear on hover */
        [data-testid="stElementToolbar"] { display: none !important; }
    </style>
""", unsafe_allow_html=True)
if "region" not in st.session_state:
    st.session_state["region"] = "UAE"

region_display = {
    "FR": "🇫🇷 France",
    "UAE": "🇦🇪 UAE",
    "KSA": "🇸🇦 KSA"
}

st.sidebar.markdown("### 🌍 Region Settings")

st.session_state["region"] = st.sidebar.selectbox(
    "Global Region Selector", 
    options=["FR", "UAE", "KSA"], 
    format_func=lambda x: region_display[x],
    index=["FR", "UAE", "KSA"].index(st.session_state["region"])
)

st.sidebar.markdown(f"**Active Environment:** Sandbox ({st.session_state['region']})")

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
with st.expander("🛠️ Developer Utility: JSON ↔ Base64 Converter"):
    mode = st.radio("Conversion Mode", ["JSON to Base64", "Base64 to JSON"], horizontal=True)
    
    if mode == "JSON to Base64":
        json_str = st.text_area("Input Raw JSON", height=200, key="json_to_b64_input")
        if st.button("Convert to Base64"):
            if json_str:
                try:
                    parsed = json.loads(json_str)
                    b64_encoded = base64.b64encode(json.dumps(parsed).encode('utf-8')).decode('utf-8')
                    st.success("Converted Successfully!")
                    st.code(b64_encoded, language="text")
                except json.JSONDecodeError:
                    st.error("Invalid JSON format. Please check your syntax.")
                except Exception as e:
                    st.error(f"Error during conversion: {e}")
            else:
                st.warning("Please paste some JSON to convert.")
                
    else:
        b64_str = st.text_area("Input Base64 String", height=200, key="b64_to_json_input")
        if st.button("Convert to JSON"):
            if b64_str:
                try:
                    decoded_bytes = base64.b64decode(b64_str.strip())
                    parsed_json = json.loads(decoded_bytes.decode('utf-8'))
                    st.success("Converted Successfully!")
                    st.json(parsed_json)
                except json.JSONDecodeError:
                    st.error("The decoded string is not valid JSON.")
                except Exception as e:
                    st.error(f"Invalid Base64 string: {e}")
            else:
                st.warning("Please paste a Base64 string to convert.")
