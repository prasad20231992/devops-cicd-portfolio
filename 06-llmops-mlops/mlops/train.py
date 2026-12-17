"""Train the SLA-breach model with MLflow tracking and a quality gate.

Exit code 1 if accuracy is below MIN_ACCURACY, so CI blocks a worse model.
"""
import os
import sys

import mlflow
import mlflow.sklearn
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split

MIN_ACCURACY = float(os.environ.get("MIN_ACCURACY", "0.90"))
MODEL_NAME = "sla-breach-model"


def make_data(n: int = 3000, seed: int = 11) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    df = pd.DataFrame({
        "priority": rng.integers(1, 4, n),
        "queue_length": rng.integers(0, 60, n),
        "agents_online": rng.integers(2, 25, n),
        "hour": rng.integers(0, 24, n),
    })
    load = df.queue_length / df.agents_online
    df["breached"] = ((load > 3) | ((df.priority == 1) & (load > 1.5))).astype(int)
    return df


def train(n_estimators: int = 150, max_depth: int = 8) -> float:
    mlflow.set_tracking_uri(os.environ.get("MLFLOW_TRACKING_URI", "sqlite:///mlflow.db"))
    mlflow.set_experiment("sla-breach")

    df = make_data()
    X, y = df.drop(columns="breached"), df["breached"]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=11, stratify=y)

    with mlflow.start_run():
        mlflow.log_params({"n_estimators": n_estimators, "max_depth": max_depth, "rows": len(df)})
        model = RandomForestClassifier(n_estimators=n_estimators, max_depth=max_depth, random_state=11)
        model.fit(X_tr, y_tr)
        preds = model.predict(X_te)
        acc, f1 = accuracy_score(y_te, preds), f1_score(y_te, preds)
        mlflow.log_metrics({"accuracy": acc, "f1": f1})

        passed = acc >= MIN_ACCURACY
        mlflow.set_tag("quality_gate", "passed" if passed else "failed")
        print(f"accuracy={acc:.3f} f1={f1:.3f} gate={'PASS' if passed else 'FAIL'} (min {MIN_ACCURACY})")
        if passed:
            # MLflow saves sklearn models in the safe "skops" format, which only loads
            # types you list as trusted. We trained this model ourselves, so the tree type is safe.
            mlflow.sklearn.log_model(model, name="model", registered_model_name=MODEL_NAME,
                                     input_example=X_te.head(2),
                                     skops_trusted_types=["sklearn.tree._tree.Tree"])
    return acc


if __name__ == "__main__":
    sys.exit(0 if train() >= MIN_ACCURACY else 1)
