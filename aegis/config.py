from pathlib import Path
import os
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = Path(os.getenv('AEGIS_DATA_PATH', ROOT / 'data/raw/machine_sensor_data.csv'))
MODEL_PATH = Path(os.getenv('AEGIS_MODEL_PATH', ROOT / 'models/failure_model.joblib'))
REPORTS_DIR = ROOT / 'reports'
RANDOM_STATE = 42
FEATURES = ['air_temperature_k','process_temperature_k','rotational_speed_rpm','torque_nm','tool_wear_min']
TARGET = 'machine_failure'
