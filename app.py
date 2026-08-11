import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from pipeline.config import GEMINI_API_KEY
from pipeline.orchestrator import generate_lesson

load_dotenv()

st.set_page_config(page_title="EduStream AI", page_icon="🎓", layout="centered")

st.title("EduStream AI")
st.caption("Transform any STEM topic into a synchronized video lesson.")

if not GEMINI_API_KEY:
    st.warning(
        "Set `GEMINI_API_KEY` in a `.env` file to generate lessons. "
        "Copy `.env.example` to `.env` and add your Google AI Studio key."
    )

topic = st.text_input(
    "Enter a topic",
    placeholder='e.g. "Explain the chain rule in calculus"',
)

col1, col2 = st.columns([1, 3])
with col1:
    generate_clicked = st.button("Generate Lesson", type="primary", disabled=not topic.strip())

if generate_clicked and topic.strip():
    status = st.empty()
    progress = st.progress(0)
    stage_messages = [
        "Writing curriculum with Gemini...",
        "Synthesizing voiceover...",
        "Analyzing audio duration...",
        "Rendering Manim animation...",
        "Stitching final video...",
        "Done!",
    ]

    def on_stage(message: str) -> None:
        status.info(message)
        if message in stage_messages:
            progress.progress(stage_messages.index(message) / (len(stage_messages) - 1))

    try:
        with st.spinner("Generating your lesson..."):
            result = generate_lesson(topic.strip(), on_stage=on_stage)

        st.success(f"Lesson ready: **{result.lesson.title}**")
        st.video(str(result.final_path))

        with open(result.final_path, "rb") as video_file:
            st.download_button(
                label="Download MP4",
                data=video_file,
                file_name=f"{result.lesson.title.replace(' ', '_')}.mp4",
                mime="video/mp4",
            )

        with st.expander("Lesson details"):
            st.write("**Script:**", result.lesson.script)
            st.write("**Keywords:**", ", ".join(result.lesson.keywords))
            st.write("**Audio duration (s):**", round(result.alignment.duration_sec, 2))
            st.write("**Output folder:**", str(result.job_dir))

    except Exception as exc:
        st.error(f"Generation failed: {exc}")

st.divider()
st.markdown(
    "**Pipeline:** Gemini → edge-tts → Manim → MoviePy  \n"
    "See `PLAN.md` for architecture details."
)
