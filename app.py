import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Sales Demand Forecasting",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Sales Demand Forecasting System")
st.write("Predict future sales using the trained XGBoost model.")

# Load trained model
model = joblib.load("models/best_model.pkl")

# Load feature-engineered dataset
df = pd.read_csv("data/feature_engineered.csv")

# Features only
X = df.drop("sales", axis=1)

st.subheader("Sample Input Data")
st.dataframe(X.head())

selected_index = st.number_input(
    "Select Row Number",
    min_value=0,
    max_value=len(X) - 1,
    value=0,
    step=1
)

sample = X.iloc[[selected_index]]

prediction = model.predict(sample)

st.subheader("Prediction Result")
st.success(f"Predicted Sales: {prediction[0]:.2f}")