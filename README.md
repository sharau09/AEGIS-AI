# AEGIS AI — Predictive Machine Failure Detection

An end-to-end educational predictive-maintenance starter project. It generates synthetic industrial sensor data, trains a Random Forest classifier, exposes predictions through FastAPI, and provides a Streamlit dashboard.

> **Safety note:** This is a learning prototype. Synthetic demonstration data is not real factory telemetry. Do not use predictions for operational safety or maintenance decisions without domain validation.

## Project modules
1. Synthetic sensor data generation
2. Data validation and preprocessing
3. Exploratory data analysis dashboard
4. Random Forest model training
5. Model evaluation (accuracy, precision, recall, F1, ROC-AUC, confusion matrix)
6. Failure probability scoring and risk bands
7. Rule-based maintenance suggestions
8. FastAPI inference endpoint
9. Streamlit monitoring dashboard
10. Pytest tests and GitHub Actions CI
11. Docker packaging

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/generate_data.py
python -m aegis.train
uvicorn aegis.api:app --reload
```
Open `http://127.0.0.1:8000/docs` for API docs. In another terminal run:
```bash
streamlit run dashboard/app.py
```

## Sample API request
```json
{"air_temperature_k":300.0,"process_temperature_k":310.0,"rotational_speed_rpm":1500,"torque_nm":40.0,"tool_wear_min":120}
```
POST to `/predict`.

## Dataset
The included generator creates synthetic labelled data locally for reproducible testing. Replace it with an appropriately licensed industrial dataset for meaningful research; update the schema if required.

## Structure
- `aegis/` — data, configuration, training, inference, API
- `dashboard/` — Streamlit UI
- `scripts/` — data generation command
- `tests/` — unit tests
- `docs/` — module documentation
- `.github/workflows/` — CI workflow
- `Dockerfile`, `docker-compose.yml` — container deployment
