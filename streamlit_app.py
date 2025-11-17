import streamlit as st
import pandas as pd
import joblib

# Load trained model (upload rf_placement_model.pkl to the same directory)
model = joblib.load('rf_placement_model.pkl')

# Page Title
st.title("Job Placement Prediction - Random Forest")

# User input form
st.header("Enter Student Details")

gender = st.selectbox("Gender", ["M", "F"])
ssc_percentage = st.number_input("SSC Percentage", 0.0, 100.0)
ssc_board = st.selectbox("SSC Board", ["Central", "Others"])
hsc_percentage = st.number_input("HSC Percentage", 0.0, 100.0)
hsc_board = st.selectbox("HSC Board", ["Central", "Others"])
hsc_subject = st.selectbox("HSC Subject", ["Science", "Commerce", "Arts"])
degree_percentage = st.number_input("Degree Percentage", 0.0, 100.0)
undergrad_degree = st.selectbox("Undergrad Degree", ["Sci&Tech", "Comm&Mgmt"])
work_experience = st.selectbox("Work Experience", ["Yes", "No"])
emp_test_percentage = st.number_input("Emp Test Percentage", 0.0, 100.0)
specialisation = st.selectbox("Specialisation", ["Mkt&HR", "Mkt&Fin"])
mba_percent = st.number_input("MBA Percentage", 0.0, 100.0)

# Manual encoding (same as training)
def encode(val, feature):
    mapping = {
        "gender": {"M":0, "F":1},
        "ssc_board": {"Central":0, "Others":1},
        "hsc_board": {"Central":0, "Others":1},
        "hsc_subject": {"Science":2, "Commerce":0, "Arts":1},
        "undergrad_degree": {"Sci&Tech":1, "Comm&Mgmt":0},
        "work_experience": {"No":0, "Yes":1},
        "specialisation": {"Mkt&HR":0, "Mkt&Fin":1},
    }
    return mapping[feature][val]

input_dict = {
    "gender": encode(gender,"gender"),
    "ssc_percentage": ssc_percentage,
    "ssc_board": encode(ssc_board,"ssc_board"),
    "hsc_percentage": hsc_percentage,
    "hsc_board": encode(hsc_board,"hsc_board"),
    "hsc_subject": encode(hsc_subject,"hsc_subject"),
    "degree_percentage": degree_percentage,
    "undergrad_degree": encode(undergrad_degree,"undergrad_degree"),
    "work_experience": encode(work_experience,"work_experience"),
    "emp_test_percentage": emp_test_percentage,
    "specialisation": encode(specialisation,"specialisation"),
    "mba_percent": mba_percent
}

# Prediction button
if st.button("Predict Placement Status"):
    input_df = pd.DataFrame([input_dict])
    prediction = model.predict(input_df)
    result = 'Placed' if prediction[0]==1 else 'Not Placed'
    st.success(f'Prediction: {result}')
