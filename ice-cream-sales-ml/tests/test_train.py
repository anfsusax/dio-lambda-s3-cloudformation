import math

import pandas as pd
import pytest
from mlflow.tracking import MlflowClient

from ice_cream_ml.train import load_dataset, train_and_register


def test_load_dataset_returns_numeric_features_and_target(tmp_path):
    path = tmp_path / "sales.csv"
    pd.DataFrame(
        {"temperature_c": [20, 25, 30, 35, 40], "sales": [70, 90, 110, 130, 150]}
    ).to_csv(path, index=False)

    features, target = load_dataset(path)

    assert list(features.columns) == ["temperature_c"]
    assert target.tolist() == [70, 90, 110, 130, 150]


@pytest.mark.parametrize(
    ("rows", "message"),
    [
        ({"temperature_c": [20, 25], "sales": [70, 90]}, "ao menos 5"),
        (
            {"temperature_c": [20, 25, 30, 35, 40], "sales": [70, 90, -1, 130, 150]},
            "não podem ser negativas",
        ),
        (
            {
                "temperature_c": [20, 25, 30, 35, 40],
                "sales": [70, 90, None, 130, 150],
            },
            "valores numéricos",
        ),
    ],
)
def test_load_dataset_rejects_invalid_data(tmp_path, rows, message):
    path = tmp_path / "sales.csv"
    pd.DataFrame(rows).to_csv(path, index=False)

    with pytest.raises(ValueError, match=message):
        load_dataset(path)


def test_training_logs_metrics_registers_model_and_saves_artifact(tmp_path):
    data_path = tmp_path / "sales.csv"
    database_path = (tmp_path / "tracking.db").as_posix()
    pd.DataFrame(
        {
            "temperature_c": [15, 18, 21, 24, 27, 30, 33, 36, 39, 42],
            "sales": [60, 69, 75, 88, 95, 107, 114, 125, 133, 146],
        }
    ).to_csv(data_path, index=False)
    tracking_uri = f"sqlite:///{database_path}"

    summary = train_and_register(
        data_path=data_path,
        artifact_dir=tmp_path / "artifacts",
        tracking_uri=tracking_uri,
    )

    assert set(summary["metrics"]) == {"mae", "rmse", "r2"}
    assert all(math.isfinite(value) for value in summary["metrics"].values())
    assert (tmp_path / "artifacts" / "model.joblib").is_file()
    client = MlflowClient(tracking_uri=tracking_uri)
    alias = client.get_model_version_by_alias(summary["model_name"], "champion")
    assert alias.run_id == summary["run_id"]
