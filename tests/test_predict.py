from aegis.predict import risk_label

def test_risk_thresholds():
    assert risk_label(0.10) == "Healthy"
    assert risk_label(0.50) == "Warning"
    assert risk_label(0.90) == "Critical"
