import json
from .config import DATA_PATH, REPORTS_DIR, FEATURES, TARGET
from .data import load_dataset

def run_eda(data_path=DATA_PATH):
    df = load_dataset(data_path)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    summary = {
        "row_count": int(len(df)),
        "failure_count": int(df[TARGET].sum()),
        "non_failure_count": int((df[TARGET] == 0).sum()),
        "failure_rate": float(df[TARGET].mean()),
        "feature_summary": df[FEATURES].describe().round(3).to_dict(),
        "correlation": df[FEATURES + [TARGET]].corr().round(3).to_dict(),
    }
    output = REPORTS_DIR / "eda_summary.json"
    output.write_text(json.dumps(summary, indent=2))
    print(f"EDA summary saved to {output}")
    print(json.dumps({k: summary[k] for k in ["row_count", "failure_count", "failure_rate"]}, indent=2))
    return summary

if __name__ == "__main__":
    run_eda()
