# Model artifact

The trained failure_model.joblib is generated locally by:

    python -m aegis.train

The binary model is intentionally not committed. Rebuild it from the included training pipeline and generated synthetic dataset. Do not load joblib/pickle artifacts from untrusted sources.
