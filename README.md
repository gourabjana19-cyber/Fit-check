## Live Demo

[Click here to try Fit Check](https://fit-check-bma7dhc22empzlhpfktpzv.streamlit.app/)
# AI Face Fat Analyzer & Fitness Studio

A modular Streamlit web application that analyzes facial proportions using MediaPipe Face Landmarker, calculates BMI and daily calorie targets (TDEE), tracks progress over time, and provides personalized coaching via the Gemini API.

## Features
- **Facial Ratio Analysis:** Uses MediaPipe Face Landmarker to measure cheekbone-to-height and jawline-to-height ratios and classify face structure.
- **BMI & TDEE Calculator:** Computes BMI, maintenance calories (Mifflin-St Jeor), and fat-loss targets.
- **Progress Tracker:** Logs weight and BMI history with interactive trend charts.
- **AI Fitness Coach:** Context-aware chat powered by Google's Gemini API (`google-genai`).

## Project Structure
```text
AI_Face_Fat_Analyzer/
├── app.py
├── styles.py
├── requirements.txt
├── .gitignore
├── .streamlit/
│   └── config.toml
└── core/
    ├── __init__.py
    ├── ai_coach.py
    ├── face_analyzer.py
    └── fitness.py
