from pathlib import Path
import numpy as np
import pandas as pd

def make_demo_data(rows=5000, seed=42):
    rng = np.random.default_rng(seed)
    air = rng.normal(300, 2, rows)
    process = air + rng.normal(10, 1.5, rows)
    rpm = np.clip(rng.normal(1500, 180, rows), 900, 2300)
    torque = np.clip(rng.normal(40, 9, rows), 5, 80)
    wear = rng.integers(0, 250, rows)
    # Demonstration-only labels, not a validated physical failure model.
    score = ((process > 312) * 1.0 + (rpm < 1150) * 0.8 +
             (torque > 58) * 0.8 + (wear > 210) * 1.0 +
             (torque * rpm > 85000) * 0.4)
    probability = 1 / (1 + np.exp(-(score - 1.55) * 2.0))
    y = rng.binomial(1, probability)
    return pd.DataFrame({
        "air_temperature_k": air.round(2),
        "process_temperature_k": process.round(2),
        "rotational_speed_rpm": rpm.round(1),
        "torque_nm": torque.round(2),
        "tool_wear_min": wear,
        "machine_failure": y,
    })

def save_demo_data(path, rows=5000):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    make_demo_data(rows=rows).to_csv(path, index=False)
    return path
