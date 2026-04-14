import streamlit as st
import pandas as pd
import numpy as np
import pickle
import xgboost

# ----------------------------
# PAGE CONFIG
# ----------------------------

st.set_page_config(
    page_title="AI Exam Score Predictor",
    page_icon="🎓",
    layout="wide"
)

# ----------------------------
# LOAD MODEL & ENCODERS
# ----------------------------

model = pickle.load(open("best_xgb_model.pkl", "rb"))
label_encoders = pickle.load(open("label_encoders.pkl", "rb"))

# ----------------------------
# FUTURISTIC STYLE
# ----------------------------

st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
color:white;
}

.big-title{
font-size:45px;
text-align:center;
font-weight:700;
}

.subtitle{
text-align:center;
font-size:18px;
color:#cfd9df;
margin-bottom:30px;
}

.card{
background:rgba(255,255,255,0.08);
padding:30px;
border-radius:15px;
backdrop-filter: blur(10px);
box-shadow:0 8px 32px rgba(0,0,0,0.3);
}

.result-box{
font-size:40px;
font-weight:bold;
text-align:center;
color:#00f5ff;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# TITLE
# ----------------------------

st.markdown('<div class="big-title">🎓 AI Exam Score Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Predict Student Performance using Machine Learning</div>', unsafe_allow_html=True)

st.write("")

# ----------------------------
# INPUT SECTION
# ----------------------------

col1, col2 = st.columns(2)

with col1:

    st.subheader("📚 Study Habits")

    study_hours = st.slider(
        "Study Hours per Day",
        0, 12, 4
    )

    class_attendance = st.slider(
        "Class Attendance (%)",
        0, 100, 75
    )

    sleep_hours = st.slider(
        "Sleep Hours",
        3, 10, 7
    )


with col2:

    st.subheader("🧠 Study Lifestyle")

    sleep_quality = st.selectbox(
        "Sleep Quality",
        ["Low", "Medium", "High"]
    )

    study_method = st.selectbox(
        "Study Method",
        ["Self-study", "Group Study", "Online", "Coaching"]
    )

    facility_rating = st.selectbox(
        "School Facility Rating",
        ["Low", "Medium", "High"]
    )


# ----------------------------
# PREDICT BUTTON
# ----------------------------

if st.button("🚀 Predict Exam Score"):

    # Create dataframe with EXACT training columns
    input_df = pd.DataFrame({
        "study_hours":[study_hours],
        "class_attendance":[class_attendance],
        "sleep_hours":[sleep_hours],
        "sleep_quality":[sleep_quality],
        "study_method":[study_method],
        "facility_rating":[facility_rating]
    })

    # Encode categorical columns
    categorical_cols = [
        "sleep_quality",
        "study_method",
        "facility_rating"
    ]

    for col in categorical_cols:
        input_df[col] = label_encoders[col].transform(input_df[col])

    # Prediction
    prediction = model.predict(input_df)[0]

    st.write("")
    st.write("")

    st.markdown(
        f'<div class="result-box">Predicted Score: {prediction:.2f}</div>',
        unsafe_allow_html=True
    )

    if prediction >= 80:
        st.success("🌟 Excellent performance expected!")

    elif prediction >= 60:
        st.info("👍 Good performance expected")

    else:
        st.warning("⚠️ Student may need improvement")