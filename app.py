import streamlit as st
import pandas as pd
import pickle
import xgboost

# ----------------------------------
# PAGE CONFIG
# ----------------------------------

st.set_page_config(
    page_title="AI Exam Score Predictor",
    page_icon="🎓",
    layout="wide"
)

# ----------------------------------
# LOAD MODEL AND ENCODERS
# ----------------------------------

model = pickle.load(open("best_xgb_model.pkl", "rb"))
label_encoders = pickle.load(open("label_encoders.pkl", "rb"))

# ----------------------------------
# FUTURISTIC STYLE
# ----------------------------------

st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
color:white;
}

.title{
text-align:center;
font-size:48px;
font-weight:700;
margin-bottom:10px;
}

.subtitle{
text-align:center;
font-size:20px;
margin-bottom:30px;
color:#cfd9df;
}

.result-box{
font-size:40px;
font-weight:bold;
text-align:center;
color:#00f5ff;
margin-top:30px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------
# TITLE
# ----------------------------------

st.markdown('<div class="title">🎓 AI Exam Score Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Predict student performance using Machine Learning</div>', unsafe_allow_html=True)

# ----------------------------------
# INPUT UI
# ----------------------------------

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

    # Dynamically read categories from label encoders

    sleep_quality = st.selectbox(
        "Sleep Quality",
        label_encoders["sleep_quality"].classes_
    )

    study_method = st.selectbox(
        "Study Method",
        label_encoders["study_method"].classes_
    )

    facility_rating = st.selectbox(
        "School Facility Rating",
        label_encoders["facility_rating"].classes_
    )

# ----------------------------------
# PREDICT BUTTON
# ----------------------------------

if st.button("🚀 Predict Exam Score"):

    # Create dataframe with exact features
    input_df = pd.DataFrame({
        "study_hours":[study_hours],
        "class_attendance":[class_attendance],
        "sleep_hours":[sleep_hours],
        "sleep_quality":[sleep_quality],
        "study_method":[study_method],
        "facility_rating":[facility_rating]
    })

    # Encode categorical features
    categorical_cols = [
        "sleep_quality",
        "study_method",
        "facility_rating"
    ]

    for col in categorical_cols:
        input_df[col] = label_encoders[col].transform(input_df[col])

    # Predict
    prediction = model.predict(input_df)[0]

    st.markdown(
        f'<div class="result-box">Predicted Score: {prediction:.2f}</div>',
        unsafe_allow_html=True
    )

    # Result feedback
    if prediction >= 80:
        st.success("🌟 Excellent performance expected!")

    elif prediction >= 60:
        st.info("👍 Good performance expected!")

    else:
        st.warning("⚠️ Student may need improvement.")