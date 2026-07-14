from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI(
    title="Loan Default Prediction API",
    version="1.0"
)

model = joblib.load("../models/final_catboost_model.pkl")


@app.get("/")
def home():
    return {"message": "Loan Default Prediction API is Running!"}

from schemas import LoanData


@app.post("/predict")
def predict(data: LoanData):

    input_df = pd.DataFrame([data.model_dump()])

    prediction = model.predict(input_df)[0]

    probability = model.predict_proba(input_df)[0][1]

    return {
        "prediction": int(prediction),
        "default_probability": round(float(probability), 4)
    }

from schemas import LoanData


@app.post("/predict")
def predict(data: LoanData):

    input_df = pd.DataFrame([data.model_dump()])

    prediction = model.predict(input_df)[0]

    probability = model.predict_proba(input_df)[0][1]

    return {
        "prediction": int(prediction),
        "default_probability": round(float(probability), 4)
    }