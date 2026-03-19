import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("models/model.pkl", "rb"))
scaler = pickle.load(open("models/scaler.pkl", "rb"))

st.title("🔩 Metal Alloy Quality Predictor")

st.write("Enter material properties:")

# Input fields
Su = st.number_input("Ultimate Strength (Su)")
Sy = st.number_input("Yield Strength (Sy)")
E = st.number_input("Young's Modulus (E)")
G = st.number_input("Shear Modulus (G)")
mu = st.number_input("Poisson Ratio (mu)")
Ro = st.number_input("Density (Ro)")

if st.button("Predict"):
    data = np.array([[Su, Sy, E, G, mu, Ro]])
    data = scaler.transform(data)

    result = model.predict(data)

    if result[0]:
        st.success("✅ Good Alloy")
    else:
        st.error("❌ Not a Good Alloy")