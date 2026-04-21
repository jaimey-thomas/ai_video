import streamlit as st
import os
import cv2

st.title("🎥 Intelligent Video Understanding System")

# Upload video
uploaded_file = st.file_uploader("Upload a video", type=["mp4"])

if uploaded_file is not None:
    # Save uploaded video
    with open("data/uploaded_video.mp4", "wb") as f:
        f.write(uploaded_file.read())

    st.success("Video uploaded successfully!")

    if st.button("Process Video"):
        st.write("Processing... please wait ⏳")

        # Run your pipeline
        os.system("python main.py")
        os.system("python enhance.py")
        os.system("python sequence.py")
        os.system("python lstm_model.py")
        os.system("python events.py")

        st.success("Processing Complete!")

        # Show events
        if os.path.exists("outputs/events.txt"):
            with open("outputs/events.txt", "r") as f:
                events = f.read()

            st.subheader("📊 Detected Events")
            st.text(events)

        # Generate simple story
        if os.path.exists("outputs/events.txt"):
            with open("outputs/events.txt", "r") as f:
                lines = f.readlines()

            story = "In the video, "

            actions = [l.strip() for l in lines[:15]]

            if "running" in " ".join(actions):
                story += "the person shows fast movement. "

            if "walking" in " ".join(actions):
                story += "the person is mostly walking. "

            if "standing" in " ".join(actions):
                story += "the person pauses at times. "

            st.subheader("🧠 AI Generated Summary")
            st.write(story)