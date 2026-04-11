# 💳 Credit Risk and Default Analysis

A machine learning web app that predicts whether a loan applicant is a **good or bad credit risk** based on financial and demographic data.

🔗 **[Live Demo](https://credit-risk-and-default-analysis-beeic8spatuymsevmyrh4x.streamlit.app/)**

---

## 📌 Overview

Uses the **German Credit Dataset** to train classification models that predict loan default risk. The best-performing model (Random Forest) is deployed as an interactive Streamlit app.

## 🧠 Models Trained

| Model | Accuracy |
|---|---|
| Decision Tree | 62% |
| XGBoost | 70% |
| **Random Forest** | **70.5% ✅** |

## 🔍 Features Used

- Age, Sex, Job
- Housing, Saving Accounts, Checking Account
- Credit Amount, Duration, Purpose

## 🛠️ Tech Stack

- **Python** — pandas, numpy, scikit-learn, xgboost, joblib
- **Visualization** — matplotlib, seaborn
- **App** — Streamlit

## 🚀 Run Locally

```bash
git clone https://github.com/kuldeepsingh6/Credit-Risk-and-Default-Analysis.git
cd Credit-Risk-and-Default-Analysis
pip install -r requirements.txt
streamlit run app.py
```

## 📁 Project Structure

```
├── main.ipynb                  # EDA, training & model selection
├── app.py                      # Streamlit web app
├── german_credit_data.csv      # Dataset
├── random_forest_credit.pkl    # Saved model
├── *_encoder.pkl               # Label encoders for categorical features
└── requirements.txt
```

---

Made by **Kuldeep Singh**
