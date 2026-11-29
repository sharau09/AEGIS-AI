import json
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix
from sklearn.model_selection import train_test_split
from .config import DATA_PATH, MODEL_PATH, REPORTS_DIR, FEATURES, TARGET, RANDOM_STATE
from .data import load_dataset

def train_model(data_path=DATA_PATH):
    df = load_dataset(data_path)
    X, y = df[FEATURES], df[TARGET]
    if y.nunique() < 2:
        raise ValueError("Training requires examples from both failure classes (0 and 1).")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y
    )
    model = RandomForestClassifier(
        n_estimators=300, max_depth=12, min_samples_leaf=2,
        class_weight="balanced", random_state=RANDOM_STATE, n_jobs=-1
    )
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    proba = model.predict_proba(X_test)[:, 1]
    metrics = {
        "rows": int(len(df)), "failure_rate": float(y.mean()),
        "accuracy": float(accuracy_score(y_test, pred)),
        "precision": float(precision_score(y_test, pred, zero_division=0)),
        "recall": float(recall_score(y_test, pred, zero_division=0)),
        "f1": float(f1_score(y_test, pred, zero_division=0)),
        "roc_auc": float(roc_auc_score(y_test, proba)) if y_test.nunique() == 2 else None,
        "confusion_matrix": confusion_matrix(y_test, pred).tolist(),
    }
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": model, "features": FEATURES}, MODEL_PATH)
    (REPORTS_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2))
    importance = sorted(zip(FEATURES, model.feature_importances_), key=lambda x: x[1], reverse=True)
    (REPORTS_DIR / "feature_importance.csv").write_text(
        "feature,importance\n" + "".join(f"{k},{v:.6f}\n" for k, v in importance)
    )
    print(json.dumps(metrics, indent=2))
    print(f"Saved model: {MODEL_PATH}")
    return metrics

if __name__ == "__main__":
    train_model()
