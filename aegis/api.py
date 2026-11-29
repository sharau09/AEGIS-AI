from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .config import MODEL_PATH
from .predict import load_model, predict_one

app = FastAPI(title="AEGIS AI API", version="1.0.0",
              description="Educational predictive-maintenance inference API.")
_model = None

class SensorReading(BaseModel):
    air_temperature_k: float = Field(..., ge=250, le=350)
    process_temperature_k: float = Field(..., ge=250, le=400)
    rotational_speed_rpm: float = Field(..., ge=0, le=10000)
    torque_nm: float = Field(..., ge=0, le=500)
    tool_wear_min: float = Field(..., ge=0, le=1000)

@app.get("/health")
def health():
    return {"status": "ok", "model_available": MODEL_PATH.exists()}

@app.post("/predict")
def predict(reading: SensorReading):
    global _model
    if not MODEL_PATH.exists():
        raise HTTPException(status_code=503, detail="Model not found. Run: python -m aegis.train")
    try:
        if _model is None: _model = load_model()
        return predict_one(reading.model_dump(), _model)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {exc}") from exc
