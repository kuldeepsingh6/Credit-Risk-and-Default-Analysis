import streamlit as st
import joblib
import pandas as pd

# Load model
model = joblib.load("random_forest_credit.pkl")

# Load encoders
categorical_cols = ["Sex", "Housing", "Saving accounts", "Checking account", "Purpose"]
encoders = {col: joblib.load(f"{col}_encoder.pkl") for col in categorical_cols}

# UI
st.title("💳 Credit Risk Prediction App")
st.write("Enter applicant information to predict credit risk")

# Inputs
age = st.number_input("Age", min_value=18, max_value=80, value=30)
sex = st.selectbox("Sex", ["male", "female"])
job = st.number_input("Job (0 - 3)", min_value=0, max_value=3, value=1)
housing = st.selectbox("Housing", ["own", "rent", "free"])

saving_accounts = st.selectbox(
    "Saving accounts",
    ["little", "moderate", "quite rich", "rich"] 
)

checking_account = st.selectbox(
    "Checking account",
    ["little", "moderate", "rich"]  # IMPORTANT FIX
)

credit_amount = st.number_input("Credit Amount", min_value=0, value=1000)
duration = st.number_input("Duration (months)", min_value=1, value=12)

purpose = st.selectbox(
    "Purpose",
    ["car", "radio/TV", "education", "furniture/equipment", "business", "domestic appliances"]
)

# Prediction
if st.button("Predict"):

    # Create dataframe (RAW)
    input_data = pd.DataFrame({
        'Age': [age],
        'Sex': [sex],
        'Job': [job],
        'Housing': [housing],
        'Saving accounts': [saving_accounts],
        'Checking account': [checking_account],
        'Credit amount': [credit_amount],
        'Duration': [duration],
        'Purpose': [purpose]
    })

    # Encode categorical columns
    for col in categorical_cols:
        input_data[col] = encoders[col].transform(input_data[col])

    # Predict
    prediction = model.predict(input_data)[0]

    # Output
    if prediction == 1:
        st.success("✅ Low Credit Risk (Good Customer)")
    else:
        st.error("❌ High Credit Risk (Bad Customer)")

st.markdown("""
    <style>
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: transparent;
        color: grey;
        text-align: center;
        padding: 10px;
        font-size: 14px;
    }
    </style>

    <div class="footer">
        Made by <b>Kuldeep Singh</b>
    </div>
""", unsafe_allow_html=True)