from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aegis.generate import save_demo_data
from aegis.config import DATA_PATH

if __name__ == "__main__":
    print(f"Generated demo dataset: {save_demo_data(DATA_PATH, rows=5000)}")
