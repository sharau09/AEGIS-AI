<div align="center">

<img src="assets/aegis-hero.svg" alt="AEGIS AI — Predictive Maintenance" width="100%">

<br>

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

**A predictive-maintenance ML prototype that translates machine sensor readings into interpretable failure-risk estimates and inspection prompts.**

[Repository](https://github.com/sharau09/AEGIS-AI) · [Architecture](#-architecture) · [Quick start](#-quick-start)

</div>

---

## Overview

Machine operating conditions can provide useful signals for maintenance planning. AEGIS AI explores a small predictive-maintenance workflow using industrial-style sensor features such as air temperature, process temperature, rotational speed, torque and tool wear.

The application validates input data, trains a class-balanced Random Forest model on generated examples, estimates a failure probability, maps it to a demonstration risk band, and exposes the result through FastAPI and Streamlit.

> **Research prototype:** The included data and labels are synthetic. This is not a certified industrial safety system and must not be used to make real maintenance, shutdown or personnel-safety decisions. Validate against representative operational data and qualified engineering review first.

## Architecture

<img src="assets/architecture.svg" alt="AEGIS AI system architecture" width="100%">

## Implemented modules

| Component | Responsibility |
|---|---|
| Synthetic data generation | Reproducible industrial-style sensor examples |
| Data validation | Required columns, missing values and target-label checks |
| Exploratory analysis | Summary statistics and feature relationships |
| Model training | Class-balanced Random Forest training and evaluation |
| Inference | Failure-probability estimate, risk band and inspection prompts |
| FastAPI | Health and prediction endpoints |
| Streamlit | Dataset exploration and interactive prediction |
| Quality workflow | Automated tests on pushes and pull requests |

## Demonstration risk bands

| Band | Display threshold |
|---|---:|
| Healthy | Below 35% |
| Warning | 35% to below 70% |
| Critical | 70% or above |

These thresholds are illustrative UI rules, not validated alarm limits or operational maintenance thresholds.

## Quick start

```bash
git clone https://github.com/sharau09/AEGIS-AI.git
cd AEGIS-AI
python -m venv .venv
```

Activate the environment and install:
```bash
pip install -r requirements.txt
python scripts/generate_data.py
python -m aegis.eda
python -m aegis.train
```

Run the API:
```bash
uvicorn aegis.api:app --reload
```
Open http://127.0.0.1:8000/docs.

In a second terminal, launch the dashboard:
```bash
streamlit run dashboard/app.py
```

## API example

Send a `POST` request to `/predict`:
```json
{
  "air_temperature_k": 300.0,
  "process_temperature_k": 310.0,
  "rotational_speed_rpm": 1500,
  "torque_nm": 40.0,
  "tool_wear_min": 120
}
```

The response contains a model-estimated failure probability, a demonstration risk band, a binary prediction and rule-based inspection prompts.

## Docker

```bash
docker compose up --build
```
FastAPI is exposed on port 8000 and Streamlit on port 8501.

## Tests

```bash
pytest -q
```
See [GitHub Actions](https://github.com/sharau09/AEGIS-AI/actions).

## Technology

Python · scikit-learn · Pandas · NumPy · FastAPI · Streamlit · Docker · Pytest

## Limitations and next milestones

The model learns from generated examples, not validated industrial failure histories. Its probability estimates and thresholds are not calibrated for any real machine. Next steps include evaluation on a licensed real-world dataset, calibration, cost-aware threshold selection, time-series forecasting, sensor streaming, authentication and audit logging.

## Author

**Sharau Jagtap** · [GitHub](https://github.com/sharau09)

<div align="center">
<sub>See the signal. Understand the risk. Plan the response.</sub>
</div>
