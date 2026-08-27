import streamlit as st
import numpy as np
import pickle
import os
model_path=os.path.join(os.path.dirname(__file__),"Rock_Mine_model(2).pkl")

# Load trained model
with open("model_path", "rb") as file:
    loaded_model= pickle.load(file)

# Page configuration
st.set_page_config(
    page_title="Rock vs Mine Prediction",
    page_icon="🔊"
)

st.title("🪨 Rock vs Mine Prediction")
st.write("Enter the 60 sonar feature values to predict whether the object is a Rock or a Mine.")

# Create 60 input fields
input_data = []

for i in range(60):
    value = st.number_input(
        f"Feature {i + 1}",
        value=0.0,
        format="%.4f"
    )
    input_data.append(value)

# Prediction button
if st.button("Predict"):

    # Convert input to numpy array
    input_data_as_numpy_array = np.asarray(input_data)

    # Reshape for one prediction
    input_data_reshaped = input_data_as_numpy_array.reshape(1, -1)

    # Prediction
    prediction = model.predict(input_data_reshaped)

    if prediction[0] == "R":
        st.success("🪨 The object is a ROCK")
    else:
        st.error("💣 The object is a MINE")
