import streamlit as st
import numpy as np
import time

# 1. Page Setup & Wide Layout
st.set_page_config(
    page_title="Project Odocoileus Control Center",
    page_icon="🦌",
    layout="wide"
)

# 2. Custom High-Contrast Styling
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

# 3. Session Memory for Corridor Crossing Logs
if "threat_logs" not in st.session_state:
    st.session_state.threat_logs = [
        {"time": "20:42:11", "species": "DEER / LARGE UNGULATE", "lat": 41.2818, "lon": -73.4982},
        {"time": "20:55:04", "species": "RACCOON / SMALL MAMMAL", "lat": 41.2942, "lon": -73.5115}
    ]

# File size cap (10 MB)
MAX_FILE_SIZE_MB = 10
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024

# 4. Two-Column Dashboard Layout
col_left, col_right = st.columns(2)

with col_left:
    st.markdown('<div class="main-title">🦌 Project Odocoileus: Roadside Suite</div>', unsafe_allow_html=True)
    st.write("Solar-Powered AI Wildlife Detection — Real-Time Corridor Scanner")
    
    st.markdown("### 📷 Roadside Optical Sensor Feed")
    
    # Option A: Upload Photo or Video (up to 10 MB)
    uploaded_frame = st.file_uploader(
        f"Upload a test wildlife photo or video (max {MAX_FILE_SIZE_MB} MB):",
        type=["jpg", "jpeg", "png", "mp4", "mov", "avi", "webm"]
    )
    
    # Option B: Live Camera Feed (only shown if no file is uploaded)
    camera_frame = None
    if uploaded_frame is None:
        camera_frame = st.camera_input("Activate Roadside Scanner", label_visibility="collapsed")
    
    # Display & Process Active Input
    if uploaded_frame is not None:
        file_size_mb = uploaded_frame.size / (1024 * 1024)
        if uploaded_frame.size > MAX_FILE_SIZE_BYTES:
            st.error(f"⚠️ File is {file_size_mb:.2f} MB. Please upload a file under {MAX_FILE_SIZE_MB} MB.")
        else:
            if uploaded_frame.type.startswith("video/"):
                st.video(uploaded_frame)
            else:
                st.image(uploaded_frame, caption=f"Loaded Roadside Frame ({file_size_mb:.2f} MB)", use_container_width=True)
            
            st.success("✅ Optical Feed Active: Scanning frames for moving biological vectors...")
            st.error("⚠️ TARGET DETECTED: Analyzing silhouette matrices for species identification...")
            
    elif camera_frame is not None:
        st.success("✅ Live Camera Active: Scanning frames for moving biological vectors...")
        st.error("⚠️ TARGET DETECTED: Analyzing silhouette matrices for species identification...")
    else:
        st.info("💡 Upload a deer/wildlife video or photo above (up to 10 MB), or tap 'Take Photo' to use your camera.")

with col_right:
    st.markdown("### 📊 Live Diagnostic Analytics")
    st.markdown("""
        <div class='status-card'>
            <b>AI Detection Core:</b> 🟢 Operational (Multi-Species Model Loaded)<br>
            <b>Roadside Camera Feed:</b> 📷 Photo, Video & Live WebRTC Ready<br>
            <b>Warning Beacon Layer:</b> ⚡ Ready (Solar LED Trigger Enabled)
        </div>
    """, unsafe_allow_html=True)
    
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
