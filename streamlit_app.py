import streamlit as st
import requests

API_URL = "http://localhost:8000/predict"

st.set_page_config(page_title="Banking Churn Predictor", layout="centered")

st.title("🏦 Banking Customer Churn Predictor")
st.write("Enter the customer details below to predict if they are likely to churn.")

with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("Age", min_value=18, max_value=100, value=35)
        balance = st.number_input("Account Balance", value=50000.0, step=1000.0)
        credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=700)
        
    with col2:
        tenure = st.number_input("Tenure (Years)", min_value=0, max_value=50, value=5)
        num_products = st.number_input("Number of Products", min_value=1, max_value=10, value=2)

    submit_button = st.form_submit_button("Predict Churn")

if submit_button:
    payload = {
        "age": float(age),
        "balance": float(balance),
        "credit_score": float(credit_score),
        "tenure": float(tenure),
        "num_products": float(num_products)
    }
    
    try:
        response = requests.post(API_URL, json=payload)
        response.raise_for_status()
        result = response.json()
        
        st.subheader("Prediction Result")
        if result["prediction"] == 1:
            st.error(f"⚠️ {result['churn_status']}")
        else:
            st.success(f"✅ {result['churn_status']}")
            
    except requests.exceptions.RequestException as e:
        st.error("Error connecting to the API. Make sure the FastAPI server is running.")
        st.error(f"Details: {str(e)}")
