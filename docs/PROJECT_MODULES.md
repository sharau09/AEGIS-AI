# AEGIS AI — Project Modules

1. **Data ingestion:** loads sensor CSV data and checks required fields.
2. **Data generation:** creates synthetic demo telemetry for offline development.
3. **Exploratory analysis:** summarizes distributions and failure rates in the dashboard.
4. **Feature preparation:** selects five sensor variables and validates binary labels.
5. **Model training:** trains a class-balanced Random Forest classifier.
6. **Model evaluation:** reports accuracy, precision, recall, F1, ROC-AUC and confusion matrix.
7. **Inference:** returns probability, predicted class, risk band and rule-based checks.
8. **REST API:** exposes health and prediction endpoints through FastAPI.
9. **Dashboard:** visualizes the sample dataset and interactive predictions in Streamlit.
10. **Testing and CI:** validates schema and risk mapping; GitHub Actions runs tests.
11. **Packaging:** Docker image and Compose services for API/dashboard.

## Production upgrades
- Replace synthetic labels with a validated, licensed industrial dataset.
- Add time-window features and machine-specific baselines.
- Calibrate probabilities and tune thresholds against maintenance costs.
- Add authentication, audit logs, model monitoring and drift detection.
- Integrate real sensor streaming (MQTT/Kafka) and alert delivery.
- Validate against domain experts before operational use.
