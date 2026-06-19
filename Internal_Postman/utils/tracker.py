import streamlit as st
from datetime import datetime

def track_event(event_name, properties=None):
    if properties is None:
        properties = {}
        
    try:
        session_id = st.runtime.scriptrunner.add_script_run_ctx().session_id
        
        event_data = {
            "timestamp": datetime.now().isoformat(),
            "session_id": session_id,
            "event": event_name,
            "properties": properties
        }
        
        # Prints tracking data to terminal for now
        print(f"[ANALYTICS] {event_data}")
        
    except Exception as e:
        # Silent fail
        pass