from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model
model = joblib.load("loan_eligibility_rf_model.joblib")

# Mapping for categorical columns (must match your training encoding)
gender_map = {"Male": 1, "Female": 0}
married_map = {"Yes": 1, "No": 0}
education_map = {"Graduate": 1, "Not Graduate": 0}
self_employed_map = {"Yes": 1, "No": 0}
dependents_map = {"0": 0, "1": 1, "2": 2, "3+": 3}
property_area_map = {"Urban": 2, "Semiurban": 1, "Rural": 0}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Collect form data
        data = {
            "Gender": gender_map[request.form['Gender']],
            "Married": married_map[request.form['Married']],
            "Dependents": dependents_map[request.form['Dependents']],
            "Education": education_map[request.form['Education']],
            "Self_Employed": self_employed_map[request.form['Self_Employed']],
            "ApplicantIncome": float(request.form['ApplicantIncome']),
            "CoapplicantIncome": float(request.form['CoapplicantIncome']),
            "LoanAmount": float(request.form['LoanAmount']),
            "Loan_Amount_Term": float(request.form['Loan_Amount_Term']),
            "Credit_History": float(request.form['Credit_History']),
            "Property_Area": property_area_map[request.form['Property_Area']]
        }

        # Convert to DataFrame
        df = pd.DataFrame([data])

        # Predict using model
        prediction = model.predict(df)[0]

        result = "✅ Eligible for Loan" if prediction == 1 else "❌ Not Eligible for Loan"

        return render_template('index.html', result=result)

    except Exception as e:
        return render_template('index.html', result=f"Error: {str(e)}")

if __name__ == '__main__':
    app.run(debug=True)
