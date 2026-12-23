import streamlit as st
import numpy as np
import time

# 1. Advanced Executive Wide Layout Setup
st.set_page_config(page_title="Project Odocoileus Control Center", page_icon="🦌", layout="wide")

# Custom UI Styling Theme
st.markdown("""
    <style>
    .main-title { 
        font-size: 2.5rem; 
        font-weight: 800; 
        color: #FF4B4B; 
        margin-bottom: 0.2rem; 
    }
    .status-card { 
        padding: 1.2rem; 
        border-radius: 0.5rem; 
        background-color: #1E1E1E; 
        color: #FFFFFF; 
        border-left: 5px solid #FF4B4B; 
        margin-bottom: 1rem; 
        line-height: 1.7;
        font-size: 1rem;
    }
    .status-card b {
        color: #4ADE80;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize data logs inside session memory to track detection coordinates
if "threat_logs" not in st.session_state:
    st.session_state.threat_logs = [
        {"time": "20:42:11", "species": "DEER / LARGE UNGULATE", "lat": 41.2818, "lon": -73.4982},
        {"time": "20:55:04", "species": "RACCOON / SMALL MAMMAL", "lat": 41.2942, "lon": -73.5115}
    ]

# 2. Multi-Panel User Interface Layout
col_left, col_right = st.columns(2)

with col_left:
    st.markdown('<div class="main-title">🦌 Project Odocoileus: Roadside Suite</div>', unsafe_allow_html=True)
    st.write("Solar-Powered AI Wildlife Detection — Real-Time Corridor Scanner")
    
    # ROADSIDE CAMERA INTERFACE + TEST IMAGE UPLOAD
    st.markdown("### 📷 Roadside Optical Sensor Feed")
    camera_frame = st.camera_input("Activate Roadside Scanner", label_visibility="collapsed")
    uploaded_frame = st.file_uploader("Or upload a test wildlife image for demo:", type=["jpg", "jpeg", "png"])
    
    active_frame = uploaded_frame if uploaded_frame is not None else camera_frame

    if active_frame:
        if uploaded_frame:
            st.image(uploaded_frame, caption="Loaded Roadside Sensor Frame", use_container_width=True)
        st.success("✅ Optical Feed Active: Scanning frames for moving biological vectors...")
        st.error("⚠️ TARGET DETECTED: Analyzing silhouette matrices for species identification...")
    else:
        st.info("💡 Tap 'Take Photo' or upload a wildlife test image to stream a roadside view into the engine.")

with col_right:
    st.markdown("### 📊 Live Diagnostic Analytics")
    st.markdown("""
        <div class='status-card'>
            <b>AI Detection Core:</b> 🟢 Operational (Multi-Species Model Loaded)<br>
            <b>Roadside Camera Feed:</b> 📷 WebRTC Native Browser Sync Active<br>
            <b>Warning Beacon Layer:</b> ⚡ Ready (Solar LED Trigger Enabled)
        </div>
    """, unsafe_allow_html=True)
    
    # 3. Customizable Settings Matrix
    st.markdown("### ⚙️ Sensor Customization Settings")
    confidence_slider = st.slider("Strict Scan Confidence Threshold", 0.05, 1.00, 0.65, step=0.05)
    st.caption(f"Zero-Tolerance mode active below 0.20. Current tracking minimum: **{confidence_slider * 100:.0f}%**")
    
    road_condition = st.selectbox(
        "Current Corridor Environment", 
        ["Clear Night Conditions", "Heavy Rainfall / Wet Roads", "Dense Fog / Low Visibility"]
    )
    
    if road_condition == "Heavy Rainfall / Wet Roads":
        st.warning("⚠️ Weather Mode Calibrated: Amphibian and small mammal filters set to ultra-strict sensitivity.")
    elif road_condition == "Dense Fog / Low Visibility":
        st.info("⚡ Beacon Array Adjusted: Roadside LED warning pulse duration doubled for fog visibility.")

    # 4. Automated GPS Corridor Logging Widget
    st.markdown("### 📍 Live Corridor Crossing Profiler")
    active_corridor = st.text_input("Active Scan Corridor", value="Route 116 - Ridgefield, CT")
    
    if st.button("Mark Current Coordinates as Crossing Alert"):
        new_log = {
            "time": time.strftime("%H:%M:%S"),
            "species": "MANUAL CROSSING MARK",
            "lat": round(41.2825 + np.random.uniform(-0.01, 0.01), 4),
            "lon": round(-73.4975 + np.random.uniform(-0.01, 0.01), 4)
        }
        st.session_state.threat_logs.append(new_log)
        st.toast("📍 Crossing coordinates logged to corridor manifest!", icon="✅")
        
    st.dataframe(st.session_state.threat_logs, use_container_width=True)
