from pathlib import Path
from typing import Any

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "penguins_model.joblib"
STATIC_DIR = BASE_DIR / "static"

CLUSTER_LABELS = {
    0: "mostly Adelie",
    1: "Gentoo",
    2: "mostly Chinstrap",
}

app = FastAPI(
    title="Penguins Cluster Predictor",
    description="Assigns a penguin to cluster 0 (mostly Adelie), 1 (Gentoo), or 2 (mostly Chinstrap).",
)

bundle: dict[str, Any] = joblib.load(MODEL_PATH)
model = bundle["model"]
scaler = bundle.get("scaler")
COLUMNS: list[str] = list(bundle["columns"])


class PenguinsRequest(BaseModel):
    bill_length_mm: float
    bill_depth_mm: float
    flipper_length_mm: float
    body_mass_g: float


@app.get("/api/info")
def info():
    return {
        "model": type(model).__name__,
        "columns": COLUMNS,
        "has_scaler": scaler is not None,
        "clusters": CLUSTER_LABELS,
    }


@app.post("/api/predict")
def predict(features: PenguinsRequest):
    try:
        data = features.model_dump()
        row = np.array([[float(data[c]) for c in COLUMNS]], dtype=float)
        if scaler is not None:
            row = scaler.transform(row)
        cluster = int(model.predict(row)[0])
        return {
            "cluster": cluster,
            "label": CLUSTER_LABELS.get(cluster, str(cluster)),
            "columns_order": COLUMNS,
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def index():
    return FileResponse(STATIC_DIR / "index.html")
