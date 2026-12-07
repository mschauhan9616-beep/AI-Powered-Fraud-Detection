
import streamlit as st
import pandas as pd
import joblib

model = joblib.load("fraud_detection_pipeline.pickle")

st.title("AI-Powered Fraud Detection")

transaction_type = st.selectbox(
    "Transaction Type",
    ["PAYMENT", "TRANSFER", "CASH_OUT", "CASH_IN", "DEBIT"]
)

amount = st.number_input("Transaction Amount", min_value=0.0)

oldbalanceOrg = st.number_input("Old Balance (Sender)", min_value=0.0)

newbalanceOrig = st.number_input("New Balance (Sender)", min_value=0.0)

oldbalanceDest = st.number_input("Old Balance (Receiver)", min_value=0.0)

newbalanceDest = st.number_input("New Balance (Receiver)", min_value=0.0)

if st.button("Predict"):

    input_data = pd.DataFrame([{
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.error("Fraudulent Transaction Suspected")
    else:
        st.success("Transaction Predicted as Genuine")
