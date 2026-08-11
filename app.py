import streamlit as st
from dotenv import load_dotenv

from pipeline.config import GEMINI_API_KEY
from pipeline.lesson_modes import LessonMode
from pipeline.orchestrator import LessonRequest, generate_lesson
from ui.components import (
    demo_chip_row,
    inject_styles,
    render_hero,
    render_metrics,
    render_result,
    render_sidebar,
)

load_dotenv()

st.set_page_config(
    page_title="EduStream AI | Your AI Video Teacher",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_styles()
render_sidebar()

render_hero()
render_metrics()

if not GEMINI_API_KEY:
    st.warning(
        "Add your `GEMINI_API_KEY` to `.env` to generate lessons. "
        "Copy from `.env.example` — get a free key at [Google AI Studio](https://aistudio.google.com/apikey)."
    )

STAGE_MESSAGES = [
    "Writing curriculum with Gemini...",
    "Synthesizing voiceover...",
    "Analyzing audio duration...",
    "Rendering Manim animation...",
    "Stitching final video...",
    "Done!",
]


def _run_generation(request: LessonRequest) -> None:
    status = st.empty()
    progress = st.progress(0)

    def on_stage(message: str) -> None:
        status.info(message)
        if message in STAGE_MESSAGES:
            progress.progress(STAGE_MESSAGES.index(message) / (len(STAGE_MESSAGES) - 1))

    try:
        with st.spinner("Your AI teacher is preparing your lesson..."):
            result = generate_lesson(request, on_stage=on_stage)
        render_result(result)
    except Exception as exc:
        st.error(f"Generation failed: {exc}")


st.markdown("## Choose how you want to learn")

tab_topic, tab_question, tab_slides = st.tabs(
    ["Learn a Topic", "Ask a Question", "From My Slides"]
)

with tab_topic:
    st.markdown(
        """
        <div class="mode-card">
            <p class="mode-title">Topic Tutor</p>
            <p class="mode-desc">Ask about any STEM concept. Get a visual chalkboard lesson with voiceover — no reading required.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    demo_chip_row("topic", "topic_input")
    topic = st.text_input(
        "What do you want to learn?",
        placeholder='e.g. "Explain photosynthesis" or "What is quantum superposition?"',
        key="topic_input",
    )
    if st.button("Generate Video Lesson", type="primary", disabled=not topic.strip(), key="topic_btn"):
        _run_generation(LessonRequest(mode=LessonMode.TOPIC, topic=topic.strip()))

with tab_question:
    st.markdown(
        """
        <div class="mode-card">
            <p class="mode-title">Homework Helper</p>
            <p class="mode-desc">Stuck on a specific problem? Paste it here. EduStream solves it step-by-step on the board — like a tutor at your desk.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    demo_chip_row("question", "problem_input")
    problem = st.text_area(
        "Your question or problem",
        placeholder="Paste the exact problem from your homework, textbook, or exam prep…",
        height=130,
        key="problem_input",
    )
    if st.button("Solve with Video Teacher", type="primary", disabled=not problem.strip(), key="question_btn"):
        _run_generation(LessonRequest(mode=LessonMode.QUESTION, problem=problem.strip()))

with tab_slides:
    st.markdown(
        """
        <div class="mode-card">
            <p class="mode-title">Slides to Video</p>
            <p class="mode-desc">Upload lecture slides (PDF). Don't read them — watch a teacher explain the ideas visually. Perfect before exams.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    uploaded = st.file_uploader(
        "Upload your slides (PDF)",
        type=["pdf"],
        help="Best with PDFs that have selectable text.",
        key="slides_upload",
    )
    slide_note = st.text_input(
        "Focus area (optional)",
        placeholder='e.g. "Exam review — chapters 4 and 5 only"',
        key="slide_note",
    )
    if uploaded:
        st.caption(f"Ready: **{uploaded.name}** ({uploaded.size // 1024} KB)")
    if st.button("Turn Slides into Video", type="primary", disabled=uploaded is None, key="slides_btn"):
        _run_generation(
            LessonRequest(
                mode=LessonMode.SLIDES,
                pdf_bytes=uploaded.getvalue(),
                pdf_filename=uploaded.name,
                student_note=slide_note.strip(),
            )
        )

st.markdown("---")
st.caption(
    "EduStream AI · ML Empowerment Build Challenge 2.0 · "
    "Democratizing visual STEM education for every student."
)
