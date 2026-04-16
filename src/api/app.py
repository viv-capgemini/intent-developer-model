import sys
from typing import List
from pathlib import Path

import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

# Allow running this file directly: `python src/api/app.py`.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from model.intent_model import IntentModel

app = FastAPI(
    title="Intent Prediction API",
    description=(
        "An API for predicting intents based on user input. "
        "This application is part of the MLOps project demonstration. "
        "Created by Vivienne Ansah."
    ),
    version="1.0.0",
    contact={
        "name": "Vivienne Ansah",
    },
    license_info={
        "name": "Apache 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },
)
model = IntentModel()


class PredictRequest(BaseModel):
    text: str


class PredictionRequest(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(payload: PredictRequest):
    print(f"Received inventor details for prediction: {payload.text}")
    return model.predict(payload.text)


@app.post("/batch-predict")
async def batch_predict_endpoint(requests: List[PredictionRequest]):
    return [model.predict(req.text) for req in requests]


if __name__ == "__main__":
    uvicorn.run("src.api.app:app", host="0.0.0.0", port=6000)
