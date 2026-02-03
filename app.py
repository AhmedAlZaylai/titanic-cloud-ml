import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("titanic_model.pkl", "rb"))

st.title("🚢 Titanic Survival Prediction")
st.write("Enter passenger details to predict survival")

# User inputs
pclass = st.selectbox("Passenger Class", [1, 2, 3])
sex = st.selectbox("Sex", ["Male", "Female"])
age = st.slider("Age", 1, 80, 30)
fare = st.slider("Fare", 0.0, 500.0, 32.0)

# Convert input
sex = 1 if sex == "Female" else 0

# Prediction
if st.button("Predict"):
    input_data = np.array([[pclass, sex, age, fare]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("🎉 Passenger would SURVIVE")
    else:
        st.error("❌ Passenger would NOT survive")
