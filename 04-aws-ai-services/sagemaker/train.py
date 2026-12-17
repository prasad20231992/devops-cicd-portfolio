"""SageMaker training script: predicts whether a ticket breaches its SLA.

SageMaker runs this inside a scikit-learn container. Input data comes from
SM_CHANNEL_TRAIN, and the model must be saved to SM_MODEL_DIR.
"""
import argparse
import os

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


def synthetic_data(n=2000, seed=7):
    rng = np.random.default_rng(seed)
    df = pd.DataFrame({
        "priority": rng.integers(1, 4, n),           # 1 = P1
        "queue_length": rng.integers(0, 60, n),
        "agents_online": rng.integers(2, 25, n),
        "hour": rng.integers(0, 24, n),
    })
    load = df.queue_length / df.agents_online
    df["breached"] = ((load > 3) | ((df.priority == 1) & (load > 1.5))).astype(int)
    return df


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-estimators", type=int, default=100)
    args = parser.parse_args()

    train_dir = os.environ.get("SM_CHANNEL_TRAIN")
    df = pd.read_csv(os.path.join(train_dir, "tickets.csv")) if train_dir else synthetic_data()
    X, y = df.drop(columns="breached"), df["breached"]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=7)

    model = RandomForestClassifier(n_estimators=args.n_estimators, random_state=7).fit(X_tr, y_tr)
    print(f"accuracy={accuracy_score(y_te, model.predict(X_te)):.3f}")   # SageMaker can scrape this metric

    joblib.dump(model, os.path.join(os.environ.get("SM_MODEL_DIR", "."), "model.joblib"))


def model_fn(model_dir):
    """Used by the SageMaker endpoint to load the model."""
    return joblib.load(os.path.join(model_dir, "model.joblib"))


if __name__ == "__main__":
    main()
