# AEGIS AI — Engineering Roadmap

This roadmap separates the current demo baseline from future enhancements.

## Baseline implemented
- [x] Reproducible synthetic sensor dataset
- [x] Required-column and target validation
- [x] Exploratory summary and correlation report
- [x] Random Forest model training
- [x] Classification metrics and feature importance output
- [x] Probability estimate and three display risk bands
- [x] FastAPI health and prediction endpoints
- [x] Streamlit demo dashboard
- [x] Unit tests and GitHub Actions workflow
- [x] Docker and Docker Compose setup
- [x] README artwork and architecture illustration

## Next: improve the ML system
- [ ] Replace synthetic labels with a licensed, domain-reviewed dataset
- [ ] Add time-aware train/validation/test splits
- [ ] Compare baseline models and tune hyperparameters
- [ ] Calibrate predicted probabilities
- [ ] Optimize risk thresholds using maintenance costs
- [ ] Add explainability and per-prediction evidence

## Next: improve the application
- [ ] Add machine registry and machine-specific history
- [ ] Persist predictions and maintenance events
- [ ] Add authentication and role-based access
- [ ] Add sensor ingestion via MQTT or Kafka
- [ ] Add alert routing and notification audit trail
- [ ] Add model/version monitoring and drift checks
- [ ] Deploy to a cloud environment with secrets management

## Acceptance principle
No planned model or deployment feature should be described as production-ready until it has tests, representative data, monitoring, documented limitations, and domain-expert review.
