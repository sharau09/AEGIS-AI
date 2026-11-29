from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import streamlit as st
import plotly.express as px
from aegis.config import DATA_PATH, MODEL_PATH, FEATURES
from aegis.data import load_dataset
from aegis.predict import load_model, predict_one

st.set_page_config(page_title="AEGIS AI | Predictive Maintenance", page_icon="🛡️", layout="wide")
st.title("🛡️ AEGIS AI")
st.caption("Intelligent predictive maintenance • Machine failure risk monitoring")
st.info("Demo mode: generated sensor data is synthetic. Do not use this prototype for real-world safety decisions.")
if not DATA_PATH.exists() or not MODEL_PATH.exists():
    st.warning("Dataset or model not found. From the project root run python scripts/generate_data.py and python -m aegis.train.")
    st.stop()
df = load_dataset(DATA_PATH)
model = load_model()
c1, c2, c3 = st.columns(3)
c1.metric("Machines in demo dataset", f"{len(df):,}")
c2.metric("Observed failure rate", f"{df.machine_failure.mean():.1%}")
c3.metric("Sensor features", len(FEATURES))
st.subheader("Dataset overview")
fig = px.histogram(df, x="rotational_speed_rpm", color=df["machine_failure"].astype(str),
                   barmode="overlay", opacity=0.7, labels={"color":"Failure (0/1)"})
st.plotly_chart(fig, use_container_width=True)
st.dataframe(df.head(20), use_container_width=True)
st.divider()
st.subheader("Try a machine reading")
with st.form("prediction_form"):
    a, b, c = st.columns(3)
    air = a.number_input("Air temperature (K)", 250.0, 350.0, 300.0)
    process = b.number_input("Process temperature (K)", 250.0, 400.0, 310.0)
    rpm = c.number_input("Rotational speed (RPM)", 0, 10000, 1500)
    d, e = st.columns(2)
    torque = d.number_input("Torque (Nm)", 0.0, 500.0, 40.0)
    wear = e.number_input("Tool wear (minutes)", 0.0, 1000.0, 120.0)
    submitted = st.form_submit_button("Predict machine risk", type="primary")
if submitted:
    payload = dict(zip(FEATURES, [air, process, rpm, torque, wear]))
    result = predict_one(payload, model)
    st.metric("Failure probability", f"{result['failure_probability']:.1%}")
    if result["risk_level"] == "Critical": st.error(f"Risk level: {result['risk_level']}")
    elif result["risk_level"] == "Warning": st.warning(f"Risk level: {result['risk_level']}")
    else: st.success(f"Risk level: {result['risk_level']}")
    st.write("Suggested checks")
    for item in result["recommendations"]: st.write(f"- {item}")
