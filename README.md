# EduStream AI

Autonomous topic-to-video pipeline for STEM education. Transforms a text prompt into a synchronized MP4 lesson with AI voiceover and Manim chalkboard animations.

**Vision:** Democratize high-quality visual STEM education — Khan Academy meets 3Blue1Brown, fully automated by AI.

## Prerequisites

- Python 3.11+
- [FFmpeg](https://ffmpeg.org/) on your PATH
- Optional: [MiKTeX](https://miktex.org/) if Manim needs LaTeX for equations
- Google AI Studio API key ([get one here](https://aistudio.google.com/apikey))

## Setup

Use **Python 3.13** (not Inkscape's bundled Python):

```bash
cd Projects/edustream-ai
py -3.13 -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
copy .env.example .env        # then add your GEMINI_API_KEY
```

Verify Manim works:

```bash
manim --version
ffmpeg -version
```

## Run

```bash
streamlit run app.py
```

Enter a STEM topic and click **Generate Lesson**.

## Pipeline

1. **Curriculum Architect** — Gemini 3.6 Flash (Interactions API) → JSON (script + Manim code)
2. **Voice Synthesizer** — edge-tts → MP3
3. **Audio Alignment** — duration stub (Whisper sync in Phase 2)
4. **Animation Engine** — Manim CE → vector MP4
5. **Production Studio** — MoviePy + FFmpeg → final synchronized MP4

## Project Structure

```
edustream-ai/
├── app.py                 # Streamlit UI
├── pipeline/
│   ├── orchestrator.py    # End-to-end pipeline
│   ├── curriculum.py      # Stage 1: Gemini
│   ├── voice.py           # Stage 2: edge-tts
│   ├── alignment.py       # Stage 3: stub
│   ├── animation.py       # Stage 4: Manim
│   └── assembly.py        # Stage 5: MoviePy
├── prompts/
├── schemas/
├── output/                # Generated jobs (gitignored)
└── PLAN.md
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `GEMINI_API_KEY` | — | Required. Google AI API key |
| `GEMINI_MODEL` | `gemini-3.6-flash` | Gemini model name (Interactions API) |
| `MAX_SCRIPT_WORDS` | `130` | Target narration length (~60–90s video) |
| `TARGET_LESSON_SECONDS` | `75` | Target Manim scene duration |
| `TTS_VOICE` | `en-US-GuyNeural` | edge-tts voice |
| `MANIM_QUALITY` | `l` | Manim quality (`l`, `m`, `h`) |
| `MANIM_TIMEOUT_SEC` | `180` | Render timeout |

## License

MIT
