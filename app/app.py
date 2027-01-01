
import streamlit as st
import sys
from pathlib import Path

# Add project root to Python path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from src.prediction import predict_student_performance


# Page configuration
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)

# Application title
st.title("🎓 Student Academic Performance Predictor")

st.write(
    "Enter the student's academic, demographic, "
    "family and lifestyle information to predict "
    "their final Mathematics grade."
)

st.info("Prediction target: Final grade (G3), on a scale of 0–20.")


# Student information form
with st.form("student_form"):

    # 1. Personal information
    st.header("1. Personal Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        school = st.selectbox("School", ["GP", "MS"])
        sex = st.selectbox("Sex", ["F", "M"])
        age = st.number_input("Age", 15, 22, 17)

    with col2:
        address = st.selectbox("Address", ["U", "R"])
        famsize = st.selectbox("Family Size", ["LE3", "GT3"])
        Pstatus = st.selectbox("Parents' Cohabitation Status", ["T", "A"])

    with col3:
        guardian = st.selectbox(
            "Guardian", ["mother", "father", "other"]
        )
        reason = st.selectbox(
            "Reason for Choosing School",
            ["home", "reputation", "course", "other"]
        )

    # 2. Family background
    st.header("2. Family Background")

    col1, col2, col3 = st.columns(3)

    with col1:
        Medu = st.selectbox("Mother's Education", [0, 1, 2, 3, 4])
        Mjob = st.selectbox(
            "Mother's Job",
            ["teacher", "health", "services", "at_home", "other"]
        )
        famrel = st.selectbox(
            "Family Relationship Quality", [1, 2, 3, 4, 5]
        )

    with col2:
        Fedu = st.selectbox("Father's Education", [0, 1, 2, 3, 4])
        Fjob = st.selectbox(
            "Father's Job",
            ["teacher", "health", "services", "at_home", "other"]
        )
        famsup = st.selectbox("Family Educational Support", ["yes", "no"])

    with col3:
        failures = st.selectbox("Past Class Failures", [0, 1, 2, 3])
        schoolsup = st.selectbox("School Educational Support", ["yes", "no"])
        paid = st.selectbox("Extra Paid Classes", ["yes", "no"])

    # 3. Academic information
    st.header("3. Academic Information")

    col1, col2 = st.columns(2)

    with col1:
        studytime = st.selectbox(
            "Weekly Study Time",
            [1, 2, 3, 4],
            format_func=lambda x: {
                1: "<2 hours",
                2: "2–5 hours",
                3: "5–10 hours",
                4: ">10 hours"
            }[x]
        )

        G1 = st.number_input("First Period Grade (G1)", 0, 20, 10)
        G2 = st.number_input("Second Period Grade (G2)", 0, 20, 10)

    with col2:
        traveltime = st.selectbox("Travel Time", [1, 2, 3, 4])
        absences = st.number_input("Number of Absences", 0, 75, 0)
        higher = st.selectbox("Wants Higher Education", ["yes", "no"])

    # 4. Lifestyle information
    st.header("4. Lifestyle Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        activities = st.selectbox("Extracurricular Activities", ["yes", "no"])
        nursery = st.selectbox("Attended Nursery School", ["yes", "no"])
        internet = st.selectbox("Internet Access at Home", ["yes", "no"])

    with col2:
        freetime = st.selectbox("Free Time After School", [1, 2, 3, 4, 5])
        goout = st.selectbox("Going Out With Friends", [1, 2, 3, 4, 5])
        romantic = st.selectbox("In a Romantic Relationship", ["yes", "no"])

    with col3:
        Dalc = st.selectbox("Workday Alcohol Consumption", [1, 2, 3, 4, 5])
        Walc = st.selectbox("Weekend Alcohol Consumption", [1, 2, 3, 4, 5])
        health = st.selectbox("Current Health Status", [1, 2, 3, 4, 5])

    # Submit
    submitted = st.form_submit_button(
        "Predict Final Grade",
        use_container_width=True
    )


# Prediction
if submitted:

    student_data = {
        "school": school,
        "sex": sex,
        "age": age,
        "address": address,
        "famsize": famsize,
        "Pstatus": Pstatus,
        "Medu": Medu,
        "Fedu": Fedu,
        "Mjob": Mjob,
        "Fjob": Fjob,
        "reason": reason,
        "guardian": guardian,
        "traveltime": traveltime,
        "studytime": studytime,
        "failures": failures,
        "schoolsup": schoolsup,
        "famsup": famsup,
        "paid": paid,
        "activities": activities,
        "nursery": nursery,
        "higher": higher,
        "internet": internet,
        "romantic": romantic,
        "famrel": famrel,
        "freetime": freetime,
        "goout": goout,
        "Dalc": Dalc,
        "Walc": Walc,
        "health": health,
        "absences": absences,
        "G1": G1,
        "G2": G2
    }

    try:
        predicted_grade = predict_student_performance(student_data)

        st.success("Prediction completed successfully!")

        st.metric(
            label="Predicted Final Grade (G3)",
            value=f"{predicted_grade:.2f} / 20"
        )

        if predicted_grade >= 16:
            st.write("Performance category: Excellent")
        elif predicted_grade >= 14:
            st.write("Performance category: Good")
        elif predicted_grade >= 10:
            st.write("Performance category: Average")
        else:
            st.write("Performance category: Poor")

    except Exception as e:
        st.error(f"Prediction failed: {e}")



