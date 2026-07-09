import streamlit as st
import joblib
import pandas as pd
from src.preprocess import preprocess_data

st.title("🎓 Student Performance Predictor")
model = joblib.load("models/model.pkl")

study_hours = st.number_input("Study Hours", min_value=0, max_value=24, value=6)
sleep_hours = st.number_input("Sleep Hours", min_value=0, max_value=24, value=8)
attendance = st.number_input("Attendance", min_value=0, max_value=100, value=90)
previous_marks = st.number_input("Previous Marks", min_value=0, max_value=100, value=75)
assignments_completed = st.number_input("Assignments Completed", min_value=0, value=8)
internet_usage = st.number_input("Internet Usage", min_value=0, value=3)

extra_activities = st.selectbox(
    "Extra Activities",
    ["Yes", "No"]
)

motivation_level = st.selectbox(
    "Motivation Level",
    ["Low", "Medium", "High"]
)

if st.button("Predict"):
        input_data = pd.DataFrame({
        "StudyHours": [study_hours],
        "SleepHours": [sleep_hours],
        "Attendance": [attendance],
        "PreviousMarks": [previous_marks],
        "AssignmentsCompleted": [assignments_completed],
        "InternetUsage": [internet_usage],
        "ExtraActivities": [extra_activities],
        "MotivationLevel": [motivation_level]
        })

        input_data = preprocess_data(input_data)

        prediction = model.predict(input_data)

        st.success(f"Predicted Exam Score: {prediction[0]:.2f}")