#  Intelligent Video Understanding System

##  Overview
An AI-powered system that analyzes videos to detect objects, track movements, recognize actions, and generate human-readable summaries.

---

##  Tech Stack
- YOLOv8 (Object Detection)
- OpenCV (Video Processing)
- LSTM (Action Recognition)
- Streamlit (UI)
- Python

---

##  Features
- Object detection & tracking
- Movement analysis (dx, dy)
- Action recognition (standing, walking, running)
- Event generation
- AI-based video summary
- Streamlit web interface

---

##  Demo Workflow
1. Upload video
2. Process using AI pipeline
3. View detected events
4. Get AI-generated summary


---

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py