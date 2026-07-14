from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
import pandas as pd
import joblib
from io import BytesIO

app = FastAPI(
    title="Loan Default Prediction API",
    version="1.0.0"
)

pipeline = joblib.load("../models/loan_default_pipeline.pkl")


@app.get("/")
def home():
    return {
        "message": "Loan Default Prediction API is running!"
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV file."
        )

    try:

        df = pd.read_csv(file.file)

        predictions = pipeline.predict(df)
        probabilities = pipeline.predict_proba(df)[:, 1]

        df["Prediction"] = predictions
        df["Default_Probability"] = probabilities

        output = BytesIO()
        df.to_csv(output, index=False)
        output.seek(0)

        return StreamingResponse(
            output,
            media_type="text/csv",
            headers={
                "Content-Disposition":
                "attachment; filename=predictions.csv"
            }
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )