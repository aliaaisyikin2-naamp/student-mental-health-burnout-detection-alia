import streamlit as st
import pandas as pd
import joblib

# Load Trained Model
model = joblib.load("burnout_model.pkl")

# Page Configuration
st.set_page_config(
    page_title="Student Mental Health and Burnout Detection",
    page_icon="🎓",
    layout="centered"
)

# Title
st.title("🎓 Student Mental Health and Burnout Detection")

st.write(
    "This application predicts the mental health risk level of a student "
)

st.divider()

# Input Features

burnout_score = st.slider(
    "Burnout Score",
    min_value=0,
    max_value=100,
    value=50
)

mental_health_index = st.slider(
    "Mental Health Index",
    min_value=0,
    max_value=100,
    value=50
)

stress_level = st.slider(
    "Stress Level",
    min_value=0,
    max_value=10,
    value=5
)

dropout_risk = st.slider(
    "Dropout Risk",
    min_value=0,
    max_value=100,
    value=50
)

anxiety_score = st.slider(
    "Anxiety Score",
    min_value=0,
    max_value=100,
    value=50
)

st.divider()

# Prediction Button

if st.button("Predict Risk Level"):

    input_data = pd.DataFrame({
        "burnout_score": [burnout_score],
        "mental_health_index": [mental_health_index],
        "stress_level": [stress_level],
        "dropout_risk": [dropout_risk],
        "anxiety_score": [anxiety_score]
    })

    prediction = model.predict(input_data)[0]

    # Risk Level Mapping
    risk_mapping = {
        0: "High Risk",
        1: "Low Risk",
        2: "Medium Risk"
    }

    result = risk_mapping.get(prediction, "Unknown")

    st.success(f"Predicted Risk Level: {result}")

    if result == "Low Risk":
        st.info(
            "The student currently shows a low mental health risk."
        )

    elif result == "Medium Risk":
        st.warning(
            "The student shows a moderate mental health risk and may require monitoring."
        )

    elif result == "High Risk":
        st.error(
            "The student shows a high mental health risk and may require immediate attention."
        )