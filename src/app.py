import streamlit as st
import cv2
from posture_detector import detect_posture, mp_pose

st.set_page_config(page_title="BodyPose Trainer", layout="wide")

st.markdown("""
    <style>
        body { background-color: #0e1117; color: white; }
        .main { background: rgba(255,255,255,0.05); border-radius: 15px; padding: 1rem; }
    </style>
""", unsafe_allow_html=True)

st.title("💪 BodyPose AI Trainer")
st.write("Real-time posture correction using your webcam!")

run = st.checkbox("Start Camera")

FRAME_WINDOW = st.image([])

if run:
    cap = cv2.VideoCapture(0)
    with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
        while run:
            ret, frame = cap.read()
            if not ret:
                st.warning("Camera not detected.")
                break

            frame = cv2.flip(frame, 1)
            frame, feedback = detect_posture(frame, pose)
            FRAME_WINDOW.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

    cap.release()
