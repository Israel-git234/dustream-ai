"""Hackathon-ready UI styles for EduStream AI."""

CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,600;0,9..40,700;1,9..40,400&family=Space+Grotesk:wght@500;600;700&display=swap');

    .stApp {
        background: linear-gradient(165deg, #0a221b 0%, #0f2e24 40%, #143528 100%);
    }

    h1, h2, h3, .hero-title {
        font-family: 'Space Grotesk', sans-serif !important;
    }

    p, label, .stMarkdown, .stCaption {
        font-family: 'DM Sans', sans-serif !important;
    }

    .hero {
        background: linear-gradient(135deg, rgba(27,77,62,0.95) 0%, rgba(15,46,36,0.98) 100%);
        border: 1px solid rgba(255, 209, 102, 0.25);
        border-radius: 20px;
        padding: 2rem 2.2rem 1.6rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 12px 40px rgba(0,0,0,0.25);
    }

    .hero-title {
        font-size: 2.4rem;
        font-weight: 700;
        color: #FFFDF7;
        margin: 0 0 0.4rem 0;
        line-height: 1.15;
    }

    .hero-sub {
        color: #C8E6D7;
        font-size: 1.05rem;
        margin: 0 0 1rem 0;
        line-height: 1.55;
    }

    .badge-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin-top: 0.75rem;
    }

    .badge {
        background: rgba(255, 209, 102, 0.15);
        border: 1px solid rgba(255, 209, 102, 0.35);
        color: #FFD166;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.02em;
    }

    .metric-card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 14px;
        padding: 1rem 1.1rem;
        text-align: center;
        height: 100%;
    }

    .metric-value {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.55rem;
        font-weight: 700;
        color: #FFD166;
        margin: 0;
    }

    .metric-label {
        color: #A8C9BA;
        font-size: 0.82rem;
        margin: 0.25rem 0 0 0;
    }

    .mode-card {
        background: rgba(0,0,0,0.15);
        border: 1px solid rgba(255,255,255,0.07);
        border-radius: 16px;
        padding: 1.25rem 1.35rem;
        margin-bottom: 0.5rem;
    }

    .mode-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.15rem;
        font-weight: 600;
        color: #FFFDF7;
        margin: 0 0 0.35rem 0;
    }

    .mode-desc {
        color: #B8D4C8;
        font-size: 0.92rem;
        margin: 0;
        line-height: 1.45;
    }

    .pipeline-step {
        background: rgba(255,255,255,0.05);
        border-left: 3px solid #FFD166;
        padding: 0.5rem 0.75rem;
        margin: 0.35rem 0;
        border-radius: 0 8px 8px 0;
        font-size: 0.85rem;
        color: #D4E8DE;
    }

    .impact-box {
        background: rgba(255, 209, 102, 0.08);
        border: 1px solid rgba(255, 209, 102, 0.2);
        border-radius: 12px;
        padding: 1rem;
        margin: 1rem 0;
    }

    div[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0a221b 0%, #0f2e24 100%);
        border-right: 1px solid rgba(255,255,255,0.06);
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #FFD166 0%, #F4B942 100%);
        color: #1a2e1a;
        font-weight: 700;
        border: none;
        border-radius: 10px;
        padding: 0.55rem 1.2rem;
    }

    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(90deg, #FFE099 0%, #FFD166 100%);
        color: #0f2e24;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
    }

    .stTabs [data-baseweb="tab"] {
        background: rgba(255,255,255,0.04);
        border-radius: 10px 10px 0 0;
        padding: 0.6rem 1rem;
        font-weight: 600;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
"""

IMPACT_METRICS = [
    ("~$0.01", "Cost per lesson"),
    ("3", "Student modes"),
    ("5", "AI pipeline stages"),
    ("75s", "Avg. video length"),
]

HACKATHON_BADGES = [
    "AI for Education",
    "Social Good",
    "Multimodal ML",
    "Best Web AI App",
]

DEMO_EXAMPLES = {
    "topic": [
        "Explain photosynthesis for a high school student",
        "What is the chain rule in calculus?",
        "How does binary search work?",
    ],
    "question": [
        "Solve for x: 2x + 5 = 17",
        "Find the derivative of f(x) = x² · sin(x)",
        "A triangle has sides 3, 4, and 5. Is it a right triangle? Prove it.",
    ],
}

PIPELINE_STEPS = [
    "Gemini 3.6 — curriculum & visual script",
    "edge-tts — natural voiceover",
    "Manim CE — animated chalkboard diagrams",
    "Whisper-ready sync engine",
    "MoviePy — final MP4 export",
]
