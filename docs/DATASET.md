# Dataset notes

The project creates a reproducible **synthetic demonstration dataset** with 5,000 rows by default.

Columns:
- air_temperature_k
- process_temperature_k
- rotational_speed_rpm
- torque_nm
- tool_wear_min
- machine_failure (0 = no failure label, 1 = failure label)

Run python scripts/generate_data.py to create data/raw/machine_sensor_data.csv.

The synthetic labels are generated from illustrative rules plus random noise. They are not validated physical failure mechanisms and must not be interpreted as real-world engineering thresholds. Use an appropriately licensed industrial dataset and domain experts for meaningful evaluation.
