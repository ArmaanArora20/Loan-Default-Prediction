import streamlit as st
import pandas as pd
import requests
from io import BytesIO

st.set_page_config(
    page_title="Loan Default Prediction",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Loan Default Prediction")
st.markdown(
    "Upload a customer CSV file to predict the probability of loan default."
)

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    try:

        input_df = pd.read_csv(uploaded_file)

        st.subheader("Uploaded Data Preview")

        st.dataframe(input_df.head())

        if st.button("Predict"):

            with st.spinner("Running predictions..."):

                uploaded_file.seek(0)

                response = requests.post(
                    "http://127.0.0.1:8000/predict",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file,
                            "text/csv"
                        )
                    }
                )

            if response.status_code == 200:

                result_df = pd.read_csv(BytesIO(response.content))

                st.success("Prediction completed successfully!")

                st.subheader("Prediction Results")

                st.dataframe(result_df.head())

                st.download_button(
                    "📥 Download Predictions",
                    response.content,
                    "predictions.csv",
                    "text/csv"
                )

            else:

                st.error("Prediction failed.")

    except Exception as e:

        st.error(f"Error: {e}")