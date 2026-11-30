
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("student_performance_model.pkl")

st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓"
)

st.title("🎓 Academic Performance Prediction")
st.write("Enter student details to predict academic performance.")

study_hours = st.number_input("Study Hours per Day", min_value=0, max_value=24, value=5)
attendance = st.number_input("Attendance (%)", min_value=0, max_value=100, value=85)
previous_marks = st.number_input("Previous Marks", min_value=0, max_value=100, value=70)
assignment_marks = st.number_input("Assignment Marks", min_value=0, max_value=100, value=75)

if st.button("Predict Result"):
    student = pd.DataFrame({
        "Study_Hours": [study_hours],
        "Attendance": [attendance],
        "Previous_Marks": [previous_marks],
        "Assignment_Marks": [assignment_marks]
    })

    prediction = model.predict(student)[0]

    if prediction == 1:
        st.success("Predicted Result: PASS 🎉")
    else:
        st.error("Predicted Result: FAIL")
