

import streamlit as st
import pickle
import pandas as pd

# Load Model
with open("car_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("columns.pkl", "rb") as f:
    columns = pickle.load(f)

st.title("🚗 Car Price Prediction")

st.write("Enter Car Details")

year = st.number_input("Year", 2000, 2026, 2020)
mileage = st.number_input("Mileage", min_value=0)
tax = st.number_input("Tax", min_value=0)
mpg = st.number_input("MPG", min_value=0.0)
engineSize = st.number_input("Engine Size", min_value=0.0)

if st.button("Predict Price"):

    input_data = pd.DataFrame(
        [[0] * len(columns)],
        columns=columns
    )

    input_data["year"] = year
    input_data["mileage"] = mileage
    input_data["tax"] = tax
    input_data["mpg"] = mpg
    input_data["engineSize"] = engineSize

    prediction = model.predict(input_data)

    st.success(f"Predicted Price: £{prediction[0]:,.2f}")
