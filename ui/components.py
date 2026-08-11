"""Reusable Streamlit UI components."""

from __future__ import annotations

import streamlit as st

from ui.styles import CUSTOM_CSS, DEMO_EXAMPLES, HACKATHON_BADGES, IMPACT_METRICS, PIPELINE_STEPS


def inject_styles() -> None:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def render_hero() -> None:
    badges = "".join(f'<span class="badge">{b}</span>' for b in HACKATHON_BADGES)
    st.markdown(
        f"""
        <div class="hero">
            <p class="hero-title">EduStream AI</p>
            <p class="hero-sub">
                Your personal AI video teacher. Turn any STEM topic, tough homework question,
                or boring lecture slides into a <strong>visual lesson</strong> — like Khan Academy
                meets 3Blue1Brown, built for students who learn by watching, not reading.
            </p>
            <div class="badge-row">{badges}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metrics() -> None:
    cols = st.columns(len(IMPACT_METRICS))
    for col, (value, label) in zip(cols, IMPACT_METRICS):
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <p class="metric-value">{value}</p>
                    <p class="metric-label">{label}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_sidebar() -> None:
    with st.sidebar:
        st.markdown("### Built for")
        st.markdown(
            """
            - **Visual learners** who struggle with dense slides
            - **Students** stuck on homework at 11pm
            - **Underfunded schools** that can't afford video production
            - **Self-studiers** preparing for exams
            """
        )

        st.markdown("---")
        st.markdown("### Tech stack")
        for step in PIPELINE_STEPS:
            st.markdown(f'<div class="pipeline-step">{step}</div>', unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### Hackathon fit")
        st.markdown(
            """
            **ML Empowerment Build Challenge 2.0**

            - Real-world education access problem
            - Multimodal AI orchestration (LLM + TTS + graphics)
            - Student-first web application
            - Scalable, pennies-per-lesson architecture
            """
        )

        st.markdown("---")
        st.markdown(
            "[GitHub Repository](https://github.com/Israel-git234/dustream-ai)  \n"
            "[ML Empowerment Foundation](https://www.instagram.com/mlempowermentfoundation/)"
        )


def demo_chip_row(mode: str, session_key: str) -> None:
    st.caption("Try a demo example:")
    cols = st.columns(len(DEMO_EXAMPLES[mode]))
    for col, example in zip(cols, DEMO_EXAMPLES[mode]):
        with col:
            label = example[:40] + "…" if len(example) > 40 else example
            if st.button(label, key=f"demo_{mode}_{hash(example) % 10_000}"):
                st.session_state[session_key] = example


def render_result(result) -> None:
    st.markdown(
        f"""
        <div class="impact-box">
            <strong>Lesson ready:</strong> {result.lesson.title}<br>
            <span style="color:#A8C9BA;">Duration: {round(result.alignment.duration_sec, 1)}s ·
            Download below to share or study offline</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.video(str(result.final_path))

    col1, col2 = st.columns(2)
    with open(result.final_path, "rb") as video_file:
        video_bytes = video_file.read()
    with col1:
        st.download_button(
            label="Download MP4",
            data=video_bytes,
            file_name=f"{result.lesson.title.replace(' ', '_')}.mp4",
            mime="video/mp4",
            use_container_width=True,
        )
    with col2:
        st.caption("Tip: Screenshot this page + your video for Devpost submission.")

    with st.expander("Transcript and details"):
        st.write("**Script:**", result.lesson.script)
        st.write("**Keywords:**", ", ".join(result.lesson.keywords))
        st.write("**Output folder:**", str(result.job_dir))
