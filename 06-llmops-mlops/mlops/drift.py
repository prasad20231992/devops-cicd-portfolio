"""Population Stability Index (PSI): a simple, explainable drift check.

PSI < 0.1  no meaningful change
0.1 - 0.25 moderate drift: investigate
> 0.25     significant drift: consider retraining
"""
import numpy as np


def psi(expected, actual, bins: int = 10) -> float:
    expected, actual = np.asarray(expected, float), np.asarray(actual, float)
    edges = np.unique(np.quantile(expected, np.linspace(0, 1, bins + 1)))
    edges[0], edges[-1] = -np.inf, np.inf
    e = np.histogram(expected, edges)[0] / len(expected)
    a = np.histogram(actual, edges)[0] / len(actual)
    e, a = np.clip(e, 1e-6, None), np.clip(a, 1e-6, None)
    return float(np.sum((a - e) * np.log(a / e)))


def verdict(score: float) -> str:
    if score < 0.1:
        return "stable"
    if score < 0.25:
        return "investigate"
    return "retrain"


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    baseline = rng.normal(20, 5, 5000)          # queue length last month
    today = rng.normal(28, 6, 1000)             # queue length today (busier)
    s = psi(baseline, today)
    print(f"PSI={s:.3f} -> {verdict(s)}")
