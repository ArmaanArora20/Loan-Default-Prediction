# 🏦 Loan Default Prediction using Machine Learning

An end-to-end Machine Learning project that predicts whether a customer is likely to default on a loan using the **Home Credit Default Risk** dataset. The project covers the complete ML lifecycle, from data preprocessing and model training to deployment using **FastAPI** and **Streamlit**.

---

## 📌 Project Overview

Loan defaults are a major financial risk for banks and lending institutions. This project builds a machine learning pipeline to identify high-risk loan applicants before loan approval.

The application supports **batch prediction** by allowing users to upload a CSV file containing customer information and receive predictions with default probabilities.

---

## ✨ Features

- 📊 Data Understanding & Exploratory Data Analysis (EDA)
- 🧹 Data Preprocessing & Feature Engineering
- 🤖 Multiple Machine Learning Model Comparison
- 🎯 Hyperparameter Tuning
- 🏆 CatBoost as Final Model
- 💾 Saved Deployment Pipeline
- 🚀 FastAPI REST API
- 🌐 Streamlit Web Application
- 📂 Batch CSV Prediction
- 📥 Download Prediction Results

---

## 🗂️ Project Structure

```text
Loan-Default-Prediction/
│
├── app/
│   ├── main.py
│   └── schemas.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── loan_default_pipeline.pkl
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   ├── 03_preprocessing_feature_engineering.ipynb
│   └── 04_model_training.ipynb
│
├── src/
│
├── streamlit_app/
│   └── app.py
│
├── requirements.txt
├── README.md
├── Dockerfile
└── .gitignore
```

---

## 📊 Dataset

**Dataset:** Home Credit Default Risk

Target Variable

| Value | Meaning |
|------:|---------|
| 0 | Loan Repaid |
| 1 | Loan Default |

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- CatBoost
- XGBoost
- LightGBM
- FastAPI
- Streamlit
- Joblib

---

## 🤖 Machine Learning Models

The following models were trained and evaluated:

- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost
- LightGBM
- CatBoost ✅ (Final Model)

---

## 📈 Evaluation Metrics

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC Score
- Confusion Matrix

CatBoost was selected as the final model due to its superior overall performance.

---

# 🚀 Running the Project

## 1️⃣ Clone Repository

```bash
git clone https://github.com/ArmaanArora20/Loan-Default-Prediction.git
cd Loan-Default-Prediction
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Run FastAPI

```bash
cd app
uvicorn main:app --reload
```

FastAPI will start at

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## 4️⃣ Run Streamlit

Open another terminal.

```bash
cd streamlit_app
streamlit run app.py
```

The application will open at

```
http://localhost:8501
```

---

# 🌐 API Endpoint

## GET /

Returns API status.

Example Response

```json
{
    "message": "Loan Default Prediction API is running!"
}
```

---

## POST /predict

Upload a CSV file containing customer information.

Returns a CSV file with:

- Prediction
- Default_Probability

---

# 📸 Application Screenshots

## Streamlit Dashboard

![Streamlit Dashboard](images/streamlit_dashboard.png)

## FastAPI Swagger UI

![FastAPI Swagger](images/swagger_api.png)

## Prediction Output

![Prediction Results](images/prediction_results.png)

---

# 🔄 Workflow

```text
Customer CSV
        │
        ▼
Streamlit Dashboard
        │
        ▼
FastAPI REST API
        │
        ▼
Loan Default Pipeline (.pkl)
        │
        ▼
CatBoost Prediction
        │
        ▼
Prediction + Default Probability
        │
        ▼
Download CSV
```

---

# 🚀 Future Improvements

- Docker Compose
- Cloud Deployment (Render / Railway / Hugging Face)
- Authentication
- Model Monitoring
- CI/CD Pipeline
- Batch Prediction Scheduling

---

# 👨‍💻 Author

**Armaan Arora**

Electronics and Communication Engineering

Thapar Institute of Engineering and Technology

GitHub: https://github.com/ArmaanArora20

---

## ⭐ If you found this project useful, consider giving it a star!