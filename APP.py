import streamlit as st
import pickle
import numpy as np

# load saved model
model = pickle.load(open("REG_NUMBER_model.pkl", "rb"))

st.title("Crop Yield Prediction App")

st.write("This app predicts crop yield based on temperature.")

# user input
temperature = st.number_input("Enter Temperature (°C):", min_value=0.0)

# prediction
if st.button("Predict Crop Yield"):
    prediction = model.predict([[temperature]])
    st.success(f"Predicted Crop Yield: {prediction[0]:.2f} tons/ha")


