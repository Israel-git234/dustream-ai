# EduStream AI — Build Plan

> **Vision:** To democratize high-quality, visual STEM education by building an autonomous engine that transforms complex academic concepts into studio-grade video lessons for pennies. Think Khan Academy meets 3Blue1Brown—fully automated by AI.

---

## Executive Summary

EduStream AI is an autonomous, multi-modal ML platform that ingests a raw academic topic and acts as a digital curriculum architect, illustrator, and voice actor. It links LLMs to open-source mathematical compilers (Manim) and text-to-speech engines to programmatically write, draw, speak, and render a synchronized video lesson from scratch in under 60 seconds.

---

## The Problem & Solution

**Problem:**
- High-quality educational videos (3Blue1Brown, Kurzgesagt) require dozens of hours of human labor per minute of footage.
- Visual learners and underfunded schools lack access to premium visual tutoring.

**Solution:**
- Bypass standard video editing entirely.
- Translate concepts into executable Python (Manim) for vector math animations.
- Pair with AI-generated voiceovers → marginal cost < $0.01 per lesson.

---

## Pipeline Architecture

```
[User Input: Topic / PDF]
          │
          ▼
┌───────────────────────────────────┐
│ Stage 1: Curriculum Architect     │  Gemini 2.5 Flash
│         → JSON (script + Manim)     │
└───────────────────────────────────┘
          │
          ▼
┌───────────────────────────────────┐
│ Stage 2: Voice Synthesizer        │  edge-tts (dev) / Gemini TTS
│         → .mp3 voiceover          │
└───────────────────────────────────┘
          │
          ▼
┌───────────────────────────────────┐
│ Stage 3: Audio Alignment Map      │  Whisper-1 / faster-whisper
│         → word-level timestamps   │  (Phase 2 — stub in MVP)
└───────────────────────────────────┘
          │
          ▼
┌───────────────────────────────────┐
│ Stage 4: Vector Animation Engine  │  Manim Community Edition
│         → vector .mp4             │
└───────────────────────────────────┘
          │
          ▼
┌───────────────────────────────────┐
│ Stage 5: Production Studio        │  MoviePy & FFmpeg
│         → sync & export final MP4 │
└───────────────────────────────────┘
          │
          ▼
[Final Synchronized MP4]
```

---

## Build Strategy: Vertical Slice First

**Principle:** Get a playable end-to-end demo before optimizing sync quality or adding features.

| Phase | Goal | Timeline |
|-------|------|----------|
| **Phase 0** | Repo scaffold, JSON contract, env setup | ~0.5 day |
| **Phase 1** | MVP vertical slice (topic → MP4) | Days 1–2 |
| **Phase 2** | Whisper word-level sync | Days 3–4 |
| **Phase 3** | Reliability, PDF, background queue | Days 5+ |

---

## Phase 0: Foundation

### Project Layout (target)

```
edustream-ai/
├── app.py                 # Streamlit entry
├── pipeline/
│   ├── orchestrator.py    # Runs stages in order
│   ├── curriculum.py      # Stage 1: Gemini
│   ├── voice.py           # Stage 2: TTS
│   ├── alignment.py       # Stage 3: Whisper (stub first)
│   ├── animation.py       # Stage 4: Manim runner
│   └── assembly.py        # Stage 5: MoviePy/FFmpeg
├── prompts/
│   └── curriculum.txt     # Versioned Gemini prompt
├── schemas/
│   └── lesson.json        # Strict output contract
├── output/                # Per-job temp dirs (gitignored)
├── requirements.txt
├── .env.example
└── PLAN.md                # This file
```

### JSON Contract (single source of truth)

```json
{
  "title": "Chain Rule",
  "script": "Short spoken lesson under ~50 words...",
  "keywords": ["derivative", "composite"],
  "manim_code": "from manim import *\n\nclass LessonScene(Scene):\n    ..."
}
```

### Tech Choices

- **Python 3.11+**, single virtualenv
- **Gemini 2.5 Flash** — curriculum + Manim code generation
- **edge-tts** — free TTS for dev and demos (no API key)
- **Manim CE** — vector animations on `#1B4D3E` chalkboard
- **MoviePy + FFmpeg** — audio/video merge
- **Streamlit** — minimal MVP UI

---

## Phase 1: MVP Vertical Slice

**Goal:** User types topic → downloads MP4 with voice + chalkboard text.

| Stage | MVP Implementation | Defer |
|-------|-------------------|-------|
| Curriculum | Gemini → script + minimal Manim (`Write()` on dark green bg) | PDF, complex diagrams |
| Voice | edge-tts → `.mp3` | Gemini TTS |
| Alignment | **Stub:** audio duration only | Whisper word timestamps |
| Manim | Subprocess render, 60s timeout | Auto-fix loop |
| Assembly | Freeze last frame if video < audio; trim if longer | Per-word sync |

### Streamlit UI (minimal)

- Text input + Generate button
- Stage progress spinner
- `st.video()` + download button

### Orchestrator Pattern

```python
def generate_lesson(topic: str) -> Path:
    job_dir = create_job_dir()
    lesson = curriculum.generate(topic)
    audio = voice.synthesize(lesson.script, job_dir)
    video = animation.render(lesson.manim_code, job_dir)
    return assembly.merge(video, audio, job_dir)
```

---

## Phase 2: Real Sync

**Goal:** Text appears when words are spoken.

1. Whisper alignment with `timestamp_granularities=["word"]`
2. Constrain Gemini to output timed segments:

```json
{
  "segments": [
    { "text": "The chain rule", "start_word": 0, "end_word": 2 },
    { "text": "combines derivatives", "start_word": 3, "end_word": 4 }
  ]
}
```

3. Map Whisper word indices → Manim `Write()` + `self.wait()` timing

**Dev tip:** Use **faster-whisper** locally ($0) during dev; Whisper-1 API for production if needed.

---

## Phase 3: Reliability & Scale

| Feature | Approach |
|---------|----------|
| Manim auto-fix | On error: send stderr + code to Gemini (max 2 retries); fallback static title scene |
| PDF input | Gemini multimodal → same JSON contract |
| Background jobs | `threading` + job ID + Streamlit polling; Redis/RQ only if needed |
| Chalkboard modes | Separate prompt templates (`chalkboard.txt` vs `graph.txt`) |

---

## Critical Engineering Decisions

### Manim Code Safety

LLM-generated Python is the main failure mode.

- Run in **subprocess** with **30–60s timeout**
- **Dedicated temp dir** per job; delete after success
- **Allowlist imports** in prompt: `manim`, `numpy` only
- **Fallback scene** if render fails twice

### Prompt Engineering (highest ROI)

- Fixed scene class name: `LessonScene`
- Max 3–5 animation steps for MVP
- Background `#1B4D3E`, chalk text `WHITE`
- Explicit: "Output valid Manim CE code only, no markdown fences"

### Cost Control (~$0.001/video target)

| Component | Dev | Production |
|-----------|-----|------------|
| Gemini Flash | ~$0.0005/call | Same |
| edge-tts | $0 | $0 |
| Whisper | faster-whisper local | Whisper-1 or stay local |
| Manim/FFmpeg | $0 local | $0 local |

---

## What NOT to Build Early

- Custom video editor UI
- Multi-user auth
- Cloud deployment
- 3Blue1Brown-level graph animations
- Full curriculum/syllabus generation (single bite-sized lesson first)

---

## Build Order Checklist

- [ ] **1.** Scaffold repo + env + empty orchestrator
- [ ] **2.** Hardcode one Manim scene + one MP3 → prove merge works
- [ ] **3.** Wire Gemini → dynamic script + code
- [ ] **4.** Streamlit wrapper
- [ ] **5.** Whisper word sync
- [ ] **6.** Error retry loop for Manim
- [ ] **7.** PDF upload
- [ ] **8.** Polish (progress UI, caching, download naming)

Steps 1–4 = demo-ready MVP. Steps 5–6 = quality jump. Steps 7–8 = hackathon polish.

---

## Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| Manim install pain on Windows | Document FFmpeg + LaTeX (MiKTeX); optional Docker |
| LLM generates broken Manim | Strict prompt + retry + fallback scene |
| Render > 60s | Lower Manim quality (`-ql`), limit animation steps |
| Streamlit timeout | Background thread + poll for result file |
| Sync drift | Phase 2 Whisper; until then, duration-based match is OK |

---

## MVP Definition of Done

- [ ] Topic → MP4 in Streamlit in one click
- [ ] Voiceover + chalkboard text on dark green background
- [ ] Video length matches audio (no awkward cutoff)
- [ ] Failed Manim render shows clear error, doesn't crash app
- [ ] Total API cost per video under ~$0.01

---

## Target Audience

- **Students:** Visual study aids for STEM topics
- **Educators:** Scale lesson plans to multimedia without video editing skills
- **EdTech startups:** Integrate video-generation API into existing apps

---

## Advanced Features (post-MVP)

- Chalkboard customizer (chalk vs 3B1B-style vector graphs)
- Automated Manim error correction loop
- Asynchronous background rendering queue
- PDF/slide deck ingestion via Gemini multimodal

---

*Last updated: 2026-08-11*
