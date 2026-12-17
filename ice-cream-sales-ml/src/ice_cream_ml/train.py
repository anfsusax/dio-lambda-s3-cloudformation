"""Treina, avalia e registra o modelo de previsão de vendas."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import joblib
import mlflow
import mlflow.sklearn
import numpy as np
import pandas as pd
from mlflow.tracking import MlflowClient
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "sales.csv"
ARTIFACT_DIR = PROJECT_ROOT / "artifacts"
MODEL_NAME = "GelatoMagicoSalesRegressor"
RANDOM_STATE = 42
TEST_SIZE = 0.2


def load_dataset(path: Path = DATA_PATH) -> tuple[pd.DataFrame, pd.Series]:
    """Carrega o CSV e rejeita dados ausentes ou valores inválidos."""
    data = pd.read_csv(path)
    required_columns = {"temperature_c", "sales"}
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        raise ValueError(f"Colunas obrigatórias ausentes: {sorted(missing_columns)}")
    if data.empty:
        raise ValueError("O arquivo de dados não contém linhas.")

    data = data.loc[:, ["temperature_c", "sales"]].apply(
        pd.to_numeric, errors="coerce"
    )
    if data.isna().any().any():
        raise ValueError("Temperatura e vendas devem conter apenas valores numéricos.")
    if (data["sales"] < 0).any():
        raise ValueError("As vendas não podem ser negativas.")
    if len(data) < 5:
        raise ValueError("São necessárias ao menos 5 linhas para treino e teste.")

    return data[["temperature_c"]].astype("float64"), data["sales"]


def train_and_register(
    data_path: Path = DATA_PATH,
    artifact_dir: Path = ARTIFACT_DIR,
    tracking_uri: str | None = None,
) -> dict[str, Any]:
    """Treina a regressão, registra a execução e salva o artefato local."""
    if tracking_uri is not None:
        mlflow.set_tracking_uri(tracking_uri)
    elif os.getenv("MLFLOW_TRACKING_URI"):
        mlflow.set_tracking_uri(os.environ["MLFLOW_TRACKING_URI"])
    else:
        database_path = (PROJECT_ROOT / "mlflow.db").as_posix()
        mlflow.set_tracking_uri(f"sqlite:///{database_path}")

    mlflow.set_experiment("gelato-magico-sales")
    features, target = load_dataset(data_path)
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )

    model = LinearRegression()
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    metrics = {
        "mae": float(mean_absolute_error(y_test, predictions)),
        "rmse": float(np.sqrt(mean_squared_error(y_test, predictions))),
        "r2": float(r2_score(y_test, predictions)),
    }

    artifact_dir.mkdir(parents=True, exist_ok=True)
    model_path = artifact_dir / "model.joblib"
    summary_path = artifact_dir / "training_summary.json"
    client = MlflowClient()

    with mlflow.start_run() as run:
        mlflow.log_params(
            {
                "model": "LinearRegression",
                "random_state": RANDOM_STATE,
                "test_size": TEST_SIZE,
                "training_rows": len(x_train),
                "test_rows": len(x_test),
            }
        )
        mlflow.log_metrics(metrics)
        model_info = mlflow.sklearn.log_model(
            sk_model=model,
            name="model",
            registered_model_name=MODEL_NAME,
            input_example=features.head(1),
        )
        client.set_registered_model_alias(
            MODEL_NAME, "champion", model_info.registered_model_version
        )

        joblib.dump(model, model_path)
        summary = {
            "run_id": run.info.run_id,
            "model_name": MODEL_NAME,
            "model_uri": f"models:/{MODEL_NAME}@champion",
            "metrics": metrics,
            "model_path": str(model_path),
        }
        summary_path.write_text(
            json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
        )

    return summary


if __name__ == "__main__":
    print(json.dumps(train_and_register(), indent=2, ensure_ascii=False))
