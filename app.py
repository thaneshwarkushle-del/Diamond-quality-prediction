import streamlit as st
import pandas as pd
import pickle

# ---- LOAD MODEL ----
with open("knn_diamondprice_pipeline.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Diamond Price Prediction")

# ---- NUMERICAL INPUTS ----
Carat = st.number_input("carat", min_value=0.0, value=1.0, step=0.01)
Depth = st.number_input("depth", min_value=0.0, value=60.0, step=0.1)
Table = st.number_input("table", min_value=0.0, value=57.0, step=0.1)

X_Dimension = st.number_input("x", min_value=0.0, value=5.0, step=0.01)
Y_Dimension = st.number_input("y", min_value=0.0, value=5.0, step=0.01)
Z_Dimension = st.number_input("z", min_value=0.0, value=3.0, step=0.01)

# ---- CATEGORICAL INPUTS (ONCE) ----
Cut = st.selectbox("cut", ["Fair", "Good", "Very Good", "Premium", "Ideal"])
Color = st.selectbox("color", ["J", "I", "H", "G", "F", "E", "D"])
Clarity = st.selectbox(
    "clarity",
    ["I1", "SI2", "SI1", "VS2", "VS1", "VVS2", "VVS1", "IF"]
)

# ---- ENCODING MAPS ----
cut_map = {
    "Fair": 0, "Good": 1, "Very Good": 2, "Premium": 3, "Ideal": 4
}

color_map = {
    "J": 0, "I": 1, "H": 2, "G": 3,
    "F": 4, "E": 5, "D": 6
}

clarity_map = {
    "I1": 0, "SI2": 1, "SI1": 2, "VS2": 3,
    "VS1": 4, "VVS2": 5, "VVS1": 6, "IF": 7
}

# ---- CREATE INPUT DATAFRAME ----
input_data = pd.DataFrame({
    "Carat": [Carat],
    "Cut": [cut_map[Cut]],
    "Color": [color_map[Color]],
    "Clarity": [clarity_map[Clarity]],
    "Depth": [Depth],
    "Table": [Table],
    "X-Dimesion": [X_Dimension],
    "Y-Dimesion": [Y_Dimension],
    "Z-Dimesion": [Z_Dimension],
})

# ---- PREDICTION ----
if st.button("Predict Diamond Price"):
    prediction = model.predict(input_data)
    st.success(f"Estimated Diamond Price: $ {prediction[0]:.2f}")
