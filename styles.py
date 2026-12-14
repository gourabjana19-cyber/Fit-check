CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

#MainMenu, footer, [data-testid="stDecoration"] {
    visibility: hidden;
}

.stApp {
    background: radial-gradient(
        circle at top right, #111c33 0%, #090d16 55%, #060911 100%
    );
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background: #0b1120;
    border-right: 1px solid rgba(148, 163, 184, 0.12);
}

.hero-box {
    background: linear-gradient(
        135deg, rgba(15, 23, 42, 0.9), rgba(30, 41, 59, 0.6)
    );
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: 18px;
    padding: 28px 32px;
    margin-bottom: 24px;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
    backdrop-filter: blur(12px);
}

.hero-tag {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #38bdf8;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.3);
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 10px;
}

.hero-title {
    font-size: 2.25rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    background: linear-gradient(90deg, #f8fafc, #38bdf8, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
}

.hero-sub {
    color: #94a3b8;
    font-size: 0.98rem;
    margin-top: 8px;
    margin-bottom: 0;
}

.glass-card {
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 16px;
    padding: 22px 24px;
    margin-bottom: 16px;
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25);
    transition: border-color 0.2s ease, transform 0.2s ease;
}

.glass-card:hover {
    border-color: rgba(56, 189, 248, 0.4);
    transform: translateY(-2px);
}

.plan-label {
    color: #38bdf8;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    font-weight: 700;
    margin-bottom: 4px;
}

.plan-value {
    color: #e2e8f0;
    font-size: 0.95rem;
    line-height: 1.5;
    margin-bottom: 14px;
}

.badge {
    display: inline-block;
    padding: 5px 14px;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 700;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid #38bdf8;
    color: #38bdf8;
}

[data-testid="stMetric"] {
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 14px;
    padding: 16px 20px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.2);
}

[data-testid="stFileUploader"] {
    background: rgba(15, 23, 42, 0.5);
    border: 1px dashed rgba(56, 189, 248, 0.35);
    border-radius: 14px;
    padding: 12px;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(15, 23, 42, 0.6);
    padding: 6px;
    border-radius: 14px;
    border: 1px solid rgba(148, 163, 184, 0.12);
}

.stTabs [data-baseweb="tab"] {
    background-color: transparent;
    border-radius: 10px;
    padding: 8px 20px;
    color: #94a3b8;
    font-weight: 600;
    border: none;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(90deg, #0284c7, #059669);
    color: #ffffff;
    box-shadow: 0 4px 12px rgba(2, 132, 199, 0.35);
}

div.stButton > button {
    background: linear-gradient(90deg, #0284c7, #059669);
    color: #ffffff;
    border: none;
    border-radius: 10px;
    padding: 0.55rem 1.35rem;
    font-weight: 600;
    transition: opacity 0.2s ease, transform 0.15s ease;
}

div.stButton > button:hover {
    opacity: 0.92;
    transform: translateY(-1px);
}
</style>
"""

HERO_HTML = """
<div class="hero-box">
    <div class="hero-tag">Computer Vision + Gemini AI</div>
    <p class="hero-title">AI Face Fat Analyzer & Fitness Studio</p>
    <p class="hero-sub">
        MediaPipe landmark ratio analysis, TDEE metrics, progress tracking,
        and personalized AI coaching.
    </p>
</div>
"""