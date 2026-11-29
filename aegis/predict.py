import joblib
import pandas as pd
from .config import MODEL_PATH, FEATURES

def load_model(path=MODEL_PATH):
    artifact = joblib.load(path)
    return artifact["model"]

def risk_label(probability):
    if probability >= 0.70: return "Critical"
    if probability >= 0.35: return "Warning"
    return "Healthy"

def predict_one(payload, model=None):
    model = model or load_model()
    row = pd.DataFrame([{k: payload[k] for k in FEATURES}], columns=FEATURES)
    probability = float(model.predict_proba(row)[0, 1])
    recommendations = []
    if payload["process_temperature_k"] > 312:
        recommendations.append("Inspect cooling and process-temperature controls.")
    if payload["rotational_speed_rpm"] < 1150:
        recommendations.append("Check motor load, drive and rotational-speed settings.")
    if payload["torque_nm"] > 58:
        recommendations.append("Inspect for excessive load or mechanical resistance.")
    if payload["tool_wear_min"] > 210:
        recommendations.append("Schedule a tool-wear inspection or replacement.")
    if not recommendations:
        recommendations.append("Continue routine monitoring and scheduled maintenance.")
    return {
        "failure_probability": round(probability, 4),
        "risk_level": risk_label(probability),
        "predicted_failure": int(probability >= 0.5),
        "recommendations": recommendations,
    }
