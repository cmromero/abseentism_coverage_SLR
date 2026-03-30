import json
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Absenteeism → Coverage Contracts",
    page_icon="📈",
    layout="centered"
)

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent
MODEL_DIR = PROJECT_ROOT / "outputs" / "model"
MODEL_PATH = MODEL_DIR / "linear_regression_model.joblib"
METADATA_PATH = MODEL_DIR / "model_metadata.json"

# -----------------------------
# Load model
# -----------------------------
@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

@st.cache_data
def load_metadata():
    if METADATA_PATH.exists():
        with open(METADATA_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def predict_coverage(model, absenteeism_days: float) -> float:
    X_new = pd.DataFrame({"dias_absentismo_it": [absenteeism_days]})
    prediction = model.predict(X_new)[0]
    return float(prediction)

# -----------------------------
# App UI
# -----------------------------
st.title("Absenteeism (IT) → Temporary Coverage Contracts")

st.write(
    "This app estimates how many temporary coverage contract days may be generated "
    "given a certain level of IT absenteeism, using a simple linear regression model."
)

st.info(
    "Input: days of IT absenteeism\n"
    "Output: estimated days of temporary coverage contracts"
)

# -----------------------------
# Model check
# -----------------------------
if not MODEL_PATH.exists():
    st.error(
        "Model file not found. Run `02_modeling.ipynb` first."
    )
    st.stop()

model = load_model()
metadata = load_metadata()

# -----------------------------
# Input
# -----------------------------
st.subheader("Input scenario")

absenteeism_days = st.number_input(
    "Enter IT absenteeism days",
    min_value=0.0,
    max_value=100000.0,
    value=3000.0,
    step=100.0
)

# -----------------------------
# Prediction
# -----------------------------
if st.button("Estimate coverage contract days"):

    predicted_days = predict_coverage(model, absenteeism_days)

    # 🔥 CORRECCIÓN CLAVE
    predicted_days = max(predicted_days, 0.0)
    predicted_days = min(predicted_days, absenteeism_days * 0.95)

    # -----------------------------
    # Output
    # -----------------------------
    st.subheader("Estimated result")

    st.metric(
        label="Predicted coverage contract days",
        value=f"{predicted_days:,.2f}"
    )

    st.write(
        f"For **{absenteeism_days:,.0f} absenteeism days**, "
        f"the model estimates approximately **{predicted_days:,.2f} coverage contract days**."
    )

# -----------------------------
# Model interpretation
# -----------------------------
st.subheader("Model interpretation")

coef = metadata.get("coefficient")
intercept = metadata.get("intercept")

if coef is not None:
    st.write(f"- Slope: **{coef:.4f}**")
    st.write(
        f"Each additional day of absenteeism is associated with "
        f"approximately **{coef:.4f} additional coverage days**."
    )

if intercept is not None:
    st.write(f"- Intercept: **{intercept:.4f}**")

# -----------------------------
# Metrics
# -----------------------------
st.subheader("Model metrics")

cols = st.columns(3)

if metadata.get("mae") is not None:
    cols[0].metric("MAE", f"{metadata['mae']:.2f}")

if metadata.get("rmse") is not None:
    cols[1].metric("RMSE", f"{metadata['rmse']:.2f}")

if metadata.get("r2") is not None:
    cols[2].metric("R²", f"{metadata['r2']:.4f}")

# -----------------------------
# Notes
# -----------------------------
st.subheader("Notes")

st.write(
    "Predictions are constrained so that coverage contract days never exceed absenteeism days. "
    "This ensures operational realism while preserving the simplicity of the model."
)