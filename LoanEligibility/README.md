🏦 Loan Eligibility Predictor

A machine-learning powered web application that predicts whether a loan applicant is eligible for a loan based on factors like income, credit history, loan amount, and more. This project uses Python, Flask, and a trained ML model to process user data and provide quick predictions.

📌 Features

✔️ User-friendly web interface

✔️ Predicts loan approval using ML classification

✔️ Data preprocessing (handling missing values, encoding, scaling)

✔️ Model training using algorithms like Logistic Regression / Random Forest

✔️ Real-time prediction through a Flask API

✔️ Portable and easy to deploy

🧠 Machine Learning Workflow

Dataset Processing

Handle missing values

Label encode categorical columns

Normalize data

Train-test split

ML Model Training

Tried multiple models

Selected best accuracy model

Saved using pickle

Prediction

User submits form

Backend processes values

Model predicts eligibility → Yes / No

Installation & Setup:-
git clone https://github.com/yourusername/LoanEligibilityPredictor.git
cd LoanEligibilityPredictor

python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt

python app.py

http://127.0.0.1:5000/
