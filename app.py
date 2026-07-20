import streamlit as st
import pickle
import numpy as np

# Load trained model
with open("logistic_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Diabetes Prediction System")

st.write("Enter the patient details below:")

Pregnancies = st.number_input("Pregnancies", min_value=0)
Glucose = st.number_input("Glucose", min_value=0)
BloodPressure = st.number_input("Blood Pressure", min_value=0)
SkinThickness = st.number_input("Skin Thickness", min_value=0)
Insulin = st.number_input("Insulin", min_value=0)
BMI = st.number_input("BMI", min_value=0.0)
DiabetesPedigreeFunction = st.number_input("Diabetes Pedigree Function", min_value=0.0)
Age = st.number_input("Age", min_value=0)

if st.button("Predict"):

    input_data = np.array([[Pregnancies,
                            Glucose,
                            BloodPressure,
                            SkinThickness,
                            Insulin,
                            BMI,
                            DiabetesPedigreeFunction,
                            Age]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("Prediction: Diabetic")
    else:
        st.success("Prediction: Not Diabetic")