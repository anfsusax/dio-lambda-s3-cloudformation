"""API HTTP para consultar previsões do modelo treinado."""

import os
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import joblib
import mlflow.pyfunc
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None, None]:
    load_model()
    yield


PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = Path(
    os.environ.get(
        "MODEL_PATH", str(PROJECT_ROOT / "artifacts" / "model.joblib")
    )
)

app = FastAPI(
    title="Gelato Mágico - previsão de vendas",
    version="1.0.0",
    lifespan=lifespan,
)
model: Any | None = None


class PredictionRequest(BaseModel):
    temperature_c: float = Field(ge=0, le=50, description="Temperatura em Celsius")


class PredictionResponse(BaseModel):
    temperature_c: float
    predicted_sales: float


def load_model() -> None:
    """Carrega o artefato local ou sinaliza claramente que falta treinar."""
    global model
    model_uri = os.getenv("MLFLOW_MODEL_URI")
    if model_uri:
        model = mlflow.pyfunc.load_model(model_uri)
        return
    if not MODEL_PATH.is_file():
        raise RuntimeError(
            f"Modelo não encontrado em {MODEL_PATH}. Execute "
            "`python -m ice_cream_ml.train` antes de iniciar a API."
        )
    model = joblib.load(MODEL_PATH)


@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest) -> PredictionResponse:
    """Estima vendas para uma temperatura dentro da faixa suportada."""
    if model is None:
        raise HTTPException(
            status_code=503, detail="Modelo ainda não foi carregado."
        )
    prediction = model.predict(pd.DataFrame({"temperature_c": [request.temperature_c]}))
    return PredictionResponse(
        temperature_c=request.temperature_c,
        predicted_sales=float(prediction[0]),
    )


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok" if model is not None else "model_not_loaded"}
