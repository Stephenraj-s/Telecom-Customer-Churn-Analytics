
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import os
import pandas as pd

app = FastAPI(
    title="Telecom Customer Churn Prediction API",
    description="Predict customer churn using Machine Learning",
    version="1.0.0"
)

# Load trained ML model
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR, "ML", "Model", "best_churn_model.pkl"
)

model = joblib.load(MODEL_PATH)


# Customer Input Schema
class CustomerData(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float
    TenureGroup: str
    ChargesGroup: str


# Home Endpoint
@app.get("/")
def home():
    return {
        "message": "Telecom Churn Prediction API is running!",
        "status": "Success"
    }


# Health Check Endpoint
@app.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "model_loaded": True
    }


# Customer Churn Prediction Endpoint
@app.post("/predict")
def predict_churn(customer: CustomerData):

    customer_data = pd.DataFrame([customer.model_dump()])

    prediction = model.predict(customer_data)[0]

    probability = model.predict_proba(customer_data)[0]

    churn_probability = float(
        probability[list(model.classes_).index("Yes")]
    )

    risk_category = (
        "High Risk" if churn_probability >= 0.70
        else "Medium Risk" if churn_probability >= 0.40
        else "Low Risk"
    )

    return {
        "prediction": str(prediction),
        "churn_probability": round(churn_probability, 4),
        "risk_category": risk_category
    }
