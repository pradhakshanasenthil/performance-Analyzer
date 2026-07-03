import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("student.pkl", "rb"))

# Page Settings
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Performance Prediction using KNN")
st.write("Fill the student details below and click Predict.")

st.divider()

hours = st.number_input("📚 Study Hours", min_value=0.0, max_value=12.0, value=5.0)

attendance = st.number_input("🏫 Attendance (%)", min_value=0, max_value=100, value=80)

assignments = st.number_input("📝 Assignments Completed", min_value=0, max_value=10, value=8)

sleep = st.number_input("😴 Sleep Hours", min_value=0.0, max_value=12.0, value=7.0)

st.divider()

if st.button("🔍 Predict"):

    data = np.array([[hours, attendance, assignments, sleep]])

    prediction = model.predict(data)

    if prediction[0] == "Yes":
        st.success("🎉 Prediction : PASS")
    else:
        st.error("❌ Prediction : FAIL")