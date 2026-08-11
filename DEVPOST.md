# Devpost Submission — EduStream AI

Copy sections below into your [Devpost project](https://devpost.com) before **Aug 15, 2026**.

---

## Project Title

**EduStream AI — Your Personal AI Video Teacher**

---

## Tagline (one line)

Turn any STEM topic, homework problem, or lecture slides into a visual video lesson in under 90 seconds — for pennies.

---

## Project Description

### Problem Statement

Millions of students are **visual learners**, yet most study materials are text-heavy slides and dense textbooks. High-quality video tutoring (Khan Academy, 3Blue1Brown) takes dozens of hours to produce per minute — making it inaccessible to underfunded schools and students who can't afford private tutors. When a student is stuck on a homework problem at midnight, or staring at 40 slides before an exam, they need a **teacher who draws and explains** — not more text to read.

### Solution Overview

**EduStream AI** is an autonomous, multimodal AI pipeline that acts as a personal video teacher. Students choose one of three modes:

1. **Learn a Topic** — type any STEM concept, get a visual chalkboard lesson
2. **Ask a Question** — paste a specific problem, get a step-by-step worked solution on video
3. **From My Slides** — upload lecture PDFs, get a tutor who explains the material visually

The system orchestrates Google Gemini (curriculum + animation code), neural text-to-speech, Manim vector graphics, and video assembly — producing a synchronized MP4 lesson automatically.

### Key Features

- **Three student modes**: topic tutor, homework helper, slides-to-video
- **Visual-first lessons**: Manim chalkboard animations (not bullet slides)
- **Step-by-step problem solving**: each solution step appears on the board
- **PDF slide ingestion**: transforms boring decks into spoken visual lessons
- **Multimodal AI pipeline**: LLM → TTS → graphics compiler → video sync
- **Cost-efficient**: ~$0.01 per lesson via optimized API usage
- **Downloadable MP4**: study offline, share with classmates

### Technologies Used

| Layer | Technology |
|-------|------------|
| LLM / Curriculum | Google Gemini 3.6 Flash (Interactions API) |
| Voice | edge-tts (Microsoft Neural Voices) |
| Animation | Manim Community Edition |
| Video assembly | MoviePy + FFmpeg |
| PDF parsing | pypdf |
| Web UI | Streamlit (Python) |
| Language | Python 3.13 |

### Target Users

- **High school & university STEM students** preparing for exams
- **Visual and neurodivergent learners** who struggle with text-only materials
- **Students in underfunded schools** without access to quality video content
- **Self-studiers** who need a tutor at 11pm before the test

### Social Impact

EduStream democratizes **studio-quality visual education** — the kind previously reserved for well-funded institutions — by reducing production cost from hours of human labor to **pennies of AI compute**. A student with only lecture slides and an internet connection can now get a personal video teacher.

---

## Prizes We're Targeting

- **AI for Education** — core mission
- **Best Web AI App** — Streamlit student-facing app
- **Most Impactful Project** — education access for underserved students
- **Best Use of Machine Learning** — multimodal orchestration pipeline
- **Most Innovative Project** — LLM → executable animation compiler → synced video

---

## Project Link

- **GitHub:** https://github.com/Israel-git234/dustream-ai
- **Live demo:** Run locally with `streamlit run app.py` (or deploy to Streamlit Cloud)

---

## Demo Script (for judges / video)

1. Open the app — show the hero and three student modes
2. **Topic mode:** "Explain photosynthesis" → play generated video
3. **Question mode:** "Solve for x: 2x + 5 = 17" → show step-by-step visual solution
4. **Slides mode:** Upload a PDF → show slide-to-video transformation
5. Highlight sidebar: tech stack, social impact, cost metrics

**Recommended demo video length:** 2–3 minutes

---

## Screenshots to Capture

1. Hero page with impact metrics and three tabs
2. Question mode with a math problem and generated video
3. Slides upload with PDF → video result
4. Sidebar showing tech stack and hackathon alignment

---

## Team Details

| Name | Role |
|------|------|
| [Your Name] | Solo developer — full stack, ML pipeline, UI |

---

## ML Empowerment Foundation

Built for the **ML Empowerment Build Challenge 2.0** — applying multimodal AI to real-world education access.

@mlempowermentfoundation
