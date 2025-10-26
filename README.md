# 💪 BodyPose Web Trainer

**BodyPose Web Trainer** is a real-time AI-powered web application that helps users perform exercises with correct posture. Using your webcam, the app detects your body posture for various exercises (push-ups, dumbbell curls, deadlifts, squats, etc.), gives live visual feedback, and tracks your performance.

---

## 🚀 Features

- **Real-time Posture Detection:**  
  Detects body keypoints using **MediaPipe** and gives instant green/red feedback.

- **Exercise Support:**  
  Supports push-ups, dumbbell curls, deadlifts, squats, planks, and lunges.

- **Rep Counting & Accuracy:**  
  Tracks repetitions and posture correctness for each exercise.

- **Visual Feedback:**  
  Skeleton overlay shows correct (green) and incorrect (red) posture.

- **Leaderboard & History:** *(future feature)*  
  Store and visualize performance over time.

- **Modern UI:**  
  Streamlit web interface with trendy dark theme and responsive layout.

---

## 🧩 Tech Stack

**Backend / AI:**
- Python 3
- OpenCV → Webcam & image processing
- MediaPipe → Pose estimation
- NumPy → Joint angle calculations

**Frontend / Web:**
- Streamlit → Interactive web interface
- streamlit-webrtc → Real-time webcam access
- TailwindCSS → Trendy UI (optional for styling)
- Chart.js / SVG → Visualize accuracy and trends

**Storage:**
- CSV / SQLite → Save user performance & leaderboard

---

## 📁 Project Structure

bodypose_web_trainer/
├── requirements.txt # Python dependencies
├── src/
│ ├── app.py # Main Streamlit app
│ ├── posture_detector.py # Pose detection and posture logic
│ └── utils/
│ └── angle_utils.py # Helper for joint angle calculations
├── static/
│ ├── style.css # Custom styling / Tailwind CSS
│ └── chart.js # Charts for performance visualization
├── data/
│ └── leaderboard.csv # Stores user scores / history
└── .gitignore # Ignore unnecessary files

yaml
Copy code

---

## ⚙️ Setup & Installation

1. **Clone the repository**

```bash
git clone git@github.com:Shoaib552/bodypose_web_trainer.git
cd bodypose_web_trainer
Create a virtual environment

bash
Copy code
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows
.venv\Scripts\activate
Install dependencies

bash
Copy code
pip install -r requirements.txt
Run the app

bash
Copy code
streamlit run src/app.py
Open your browser → http://localhost:8501 → enjoy real-time posture feedback!

📝 Usage
Click Start Camera checkbox to activate webcam.

Perform exercises in front of the camera.

Green skeleton → correct posture

Red skeleton → posture correction needed

Optional: future leaderboard tracks your session scores.

🛠️ Future Enhancements
Multi-exercise support with custom angle thresholds

Reps & sets tracking per exercise

Leaderboard & performance graphs

Audio feedback for posture corrections

Mobile-friendly web version

Advanced 3D pose estimation for higher accuracy

⚡ Notes / Tips
Ensure webcam permissions are enabled in your browser.

Large files or datasets should not be uploaded to GitHub; .gitignore handles this.

Use requirements.txt to install dependencies — do not push .venv/.

🔗 References
MediaPipe Pose

Streamlit

streamlit-webrtc