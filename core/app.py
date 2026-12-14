import datetime
import os
import pandas as pd
import streamlit as st
from styles import CUSTOM_CSS, HERO_HTML
from core.ai_coach import ask_ai
from core.face_analyzer import analyze_face
from core.fitness import calc_tdee, get_bmi_info, get_fitness_plan

st.set_page_config(
    page_title="AI Face Fat Analyzer",
    layout="wide",
)

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
st.markdown(HERO_HTML, unsafe_allow_html=True)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "progress_log" not in st.session_state:
    st.session_state.progress_log = []


def get_api_key():
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return os.getenv("GEMINI_API_KEY", "")


api_key = get_api_key()

with st.sidebar:
    st.markdown("### Configuration")
    model_name = st.selectbox(
        "Model",
        [
            "gemini-3.5-flash-lite",
            "gemini-3.8-flash",
            "gemini-3.6-flash",
        ],
        index=0,
    )
    st.markdown("---")
    st.markdown("### Workflow")
    st.markdown(
        "1. Upload or capture a front-facing photo\n"
        "2. Calculate BMI and daily calories\n"
        "3. Log measurements over time\n"
        "4. Consult the AI fitness coach"
    )
    st.markdown("---")
    st.caption("For educational use only. Not medical advice.")

tab1, tab2, tab3, tab4 = st.tabs(
    ["Face Analysis", "BMI & Calories", "Progress Tracker", "AI Coach"]
)

with tab1:
    option = st.radio(
        "Input Source", ["Upload Image", "Use Camera"], horizontal=True
    )

    uploaded_file = None
    if option == "Upload Image":
        uploaded_file = st.file_uploader(
            "Upload a clear front-facing photo",
            type=["jpg", "jpeg", "png"],
        )
    else:
        uploaded_file = st.camera_input("Take a picture")

    if uploaded_file is not None:
        img_rgb, result, error = analyze_face(uploaded_file.read())

        if error:
            st.warning(error)
        else:
            col_img, col_info = st.columns([1, 1], gap="large")
            with col_img:
                st.markdown(
                    '<div class="plan-label">Detected Output</div>',
                    unsafe_allow_html=True,
                )
                st.image(img_rgb, use_container_width=True)

            if result:
                plan = get_fitness_plan(result)
                card_html = (
                    '<div class="glass-card">'
                    '<div class="plan-label">Classification</div>'
                    '<div style="margin-bottom:16px">'
                    f'<span class="badge">{result}</span></div>'
                    '<div class="plan-label">Primary Goal</div>'
                    f'<div class="plan-value">{plan["goal"]}</div>'
                    '<div class="plan-label">Nutrition</div>'
                    f'<div class="plan-value">{plan["diet"]}</div>'
                    '<div class="plan-label">Training</div>'
                    f'<div class="plan-value">{plan["exercise"]}</div>'
                    '<div class="plan-label">Key Tip</div>'
                    f'<div class="plan-value">{plan["tip"]}</div>'
                    "</div>"
                )
                with col_info:
                    st.markdown(card_html, unsafe_allow_html=True)
                    if api_key:
                        with st.spinner("Generating AI insight..."):
                            prompt = (
                                "Give one specific 2-sentence "
                                "fitness tip for someone with a "
                                f"'{result}' face shape."
                            )
                            ai_tip = ask_ai(
                                api_key,
                                model_name,
                                prompt,
                                context=f"Face shape: {result}",
                            )
                        st.info(f"AI Insight: {ai_tip}")
    else:
        st.info("Upload or capture a photo to start analysis.")

with tab2:
    c1, c2 = st.columns(2, gap="large")
    with c1:
        weight = st.number_input(
            "Weight (kg)",
            min_value=1.0,
            max_value=300.0,
            value=70.0,
            step=0.5,
        )
        height = st.number_input(
            "Height (cm)",
            min_value=50.0,
            max_value=250.0,
            value=170.0,
            step=0.5,
        )

    with c2:
        age = st.number_input("Age", min_value=10, max_value=100, value=25)
        gender = st.selectbox("Gender", ["Male", "Female"])
        activity = st.selectbox(
            "Activity Level",
            [
                "Sedentary (desk job, no exercise)",
                "Lightly active (1-3 days/week)",
                "Moderately active (3-5 days/week)",
                "Very active (6-7 days/week)",
                "Athlete (2x training/day)",
            ],
        )

    if weight > 0 and height > 0:
        bmi = weight / ((height / 100) ** 2)
        bmi_label, bmi_color = get_bmi_info(bmi)
        tdee = calc_tdee(weight, height, age, gender, activity)

        st.markdown("---")
        b1, b2, b3 = st.columns(3)
        b1.metric("BMI", f"{bmi:.1f}", bmi_label)
        b2.metric("Maintenance (TDEE)", f"{tdee:.0f} kcal")
        b3.metric("Fat Loss Target", f"{tdee - 400:.0f} kcal")

        bar_width = min(bmi / 40 * 100, 100)
        bar_html = (
            '<div class="glass-card" style="margin-top:16px">'
            '<div class="plan-label">BMI Scale</div>'
            '<div style="background:#0f172a;border-radius:999px;'
            'height:14px;width:100%;margin:10px 0">'
            f'<div style="background:{bmi_color};border-radius:999px;'
            f'height:14px;width:{bar_width:.0f}%"></div>'
            "</div>"
            f"<div style='color:{bmi_color};font-weight:700'>"
            f"Status: {bmi_label}</div>"
            "</div>"
        )
        st.markdown(bar_html, unsafe_allow_html=True)

        if st.button("Save to Progress Log"):
            st.session_state.progress_log.append(
                {
                    "date": str(datetime.date.today()),
                    "weight": weight,
                    "bmi": round(bmi, 2),
                }
            )
            st.success("Entry saved to Progress Tracker.")

with tab3:
    if not st.session_state.progress_log:
        st.info("No entries yet. Save metrics from the BMI & Calories tab.")
    else:
        df = pd.DataFrame(st.session_state.progress_log)
        st.dataframe(df, use_container_width=True)
        st.line_chart(df.set_index("date")[["weight", "bmi"]])

        if st.button("Clear Progress Log"):
            st.session_state.progress_log = []
            st.rerun()

with tab4:
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_input = st.chat_input(
        "Ask about workouts, nutrition, or fat loss..."
    )
    if user_input:
        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = ask_ai(
                    api_key,
                    model_name,
                    user_input,
                    chat_history=st.session_state.chat_history,
                )
            st.write(answer)

        st.session_state.chat_history.append(
            {"role": "user", "content": user_input}
        )
        st.session_state.chat_history.append(
            {"role": "assistant", "content": answer}
        )

    if st.session_state.chat_history:
        if st.button("Clear Chat"):
            st.session_state.chat_history = []
            st.rerun()