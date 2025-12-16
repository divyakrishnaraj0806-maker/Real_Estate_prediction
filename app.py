import streamlit as st
import pickle
import numpy as np

# Load model and scaler
loaded_model = pickle.load(open('trained_model.sav', 'rb'))
st.title("🏠 Real Estate Price Prediction")

st.write("Enter property details:")

# Inputs based on dataset
house_age = st.number_input("House Age (years)", min_value=0.0)
distance_mrt = st.number_input("Distance to Nearest MRT Station (meters)", min_value=0.0)
stores = st.number_input("Number of Convenience Stores", min_value=0)
latitude = st.number_input("Latitude")
longitude = st.number_input("Longitude")

if st.button("Predict Price"):
    input_data = np.array([[house_age, distance_mrt, stores, latitude, longitude]])
    prediction=loaded_model.predict(input_data)
    st.success(f"💰 Predicted House Price (per unit area): {prediction[0]:.2f}")