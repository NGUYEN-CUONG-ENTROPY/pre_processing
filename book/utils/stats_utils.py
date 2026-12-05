"""Statistical tests, multicollinearity, outlier overlap, and metric persistence utilities."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.outliers_influence import variance_inflation_factor


def littles_mcar_test(
    df: pd.DataFrame,
    numeric_cols: list[str] | None = None,
    pattern_cols: list[str] | None = None,
) -> dict[str, Any]:
    """Compute Little's (1988) MCAR chi-square test statistic.

    Groups observations by distinct missingness patterns across `pattern_cols`
    (defaults to all columns with at least one missing value) and tests whether
    the means of observed `numeric_cols` differ across missingness patterns.

    Formula:
        d^2 = sum_{j=1}^{J} m_j * (y_bar_{obs,j} - mu_hat_{obs,j})^T
              * Sigma_hat_{obs,j}^{-1} * (y_bar_{obs,j} - mu_hat_{obs,j})
    Under H0 (MCAR), d^2 ~ chi2(df = sum_j p_j - p_total).
    """
    if numeric_cols is None:
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    if pattern_cols is None:
        pattern_cols = [c for c in df.columns if df[c].isna().any()]

    if not pattern_cols:
        return {
            "chi2": 0.0,
            "df": 0,
            "p_value": 1.0,
            "n_patterns": 1,
            "pattern_cols": [],
            "numeric_cols": numeric_cols,
        }

    num_df = df[numeric_cols].astype(float)
    # Overall mean and covariance (using pairwise complete observations)
    mu_hat = num_df.mean(axis=0).values
    sigma_hat = num_df.cov().values

    # Build missingness pattern key from all columns that have missingness
    miss_mask = df[pattern_cols].isna().astype(int)
    pattern_keys = miss_mask.apply(lambda r: "".join(r.astype(str)), axis=1)

    d2 = 0.0
    total_obs_dims = 0
    unique_patterns = pattern_keys.unique()

    for pat in unique_patterns:
        idx = pattern_keys == pat
        sub = num_df.loc[idx]
        m_j = len(sub)
        if m_j == 0:
            continue
        obs_cols = [i for i, c in enumerate(numeric_cols) if sub[c].notna().any()]
        if not obs_cols:
            continue

        y_bar_j = sub.iloc[:, obs_cols].mean(axis=0).values
        mu_j = mu_hat[obs_cols]
        sig_j = sigma_hat[np.ix_(obs_cols, obs_cols)]
        # Regularize slightly in case of near-singular covariance
        sig_inv = np.linalg.pinv(sig_j)
        diff = y_bar_j - mu_j
        d2 += float(m_j * (diff.T @ sig_inv @ diff))
        total_obs_dims += len(obs_cols)

    dof = max(total_obs_dims - len(numeric_cols), 1)
    p_value = float(stats.chi2.sf(d2, df=dof))
    log10_p = float(stats.chi2.logsf(d2, df=dof) / np.log(10.0))

    return {
        "chi2": round(d2, 4),
        "df": int(dof),
        "p_value": p_value,
        "log10_p": round(log10_p, 2),
        "n_patterns": int(len(unique_patterns)),
        "pattern_cols": pattern_cols,
        "numeric_cols": numeric_cols,
    }


def compute_vif(X: pd.DataFrame) -> pd.DataFrame:
    """Compute Variance Inflation Factor (VIF) for every column in numeric DataFrame X."""
    X_clean = X.select_dtypes(include=[np.number]).dropna().copy()
    # Drop zero-variance columns to avoid division by zero
    non_const = [c for c in X_clean.columns if X_clean[c].nunique() > 1]
    X_clean = X_clean[non_const].astype(float)

    # Add intercept column for proper VIF calculation
    X_with_const = X_clean.copy()
    X_with_const.insert(0, "_const_", 1.0)
    values = X_with_const.values

    records = []
    with np.errstate(divide="ignore", invalid="ignore"):
        for i, col in enumerate(X_clean.columns, start=1):
            try:
                vif_val = float(variance_inflation_factor(values, i))
            except Exception:
                vif_val = float("inf")
            records.append({"feature": col, "VIF": vif_val})

    return pd.DataFrame(records).sort_values("VIF", ascending=False).reset_index(drop=True)


def jaccard_matrix(mask_dict: dict[str, np.ndarray]) -> pd.DataFrame:
    """Compute pairwise Jaccard similarity matrix between boolean outlier indicator masks."""
    names = list(mask_dict.keys())
    mat = np.zeros((len(names), len(names)), dtype=float)
    for i, n1 in enumerate(names):
        m1 = np.asarray(mask_dict[n1], dtype=bool)
        for j, n2 in enumerate(names):
            m2 = np.asarray(mask_dict[n2], dtype=bool)
            union = np.logical_or(m1, m2).sum()
            inter = np.logical_and(m1, m2).sum()
            mat[i, j] = float(inter / union) if union > 0 else 0.0
    return pd.DataFrame(mat, index=names, columns=names)


def _json_default(obj: Any) -> Any:
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.floating,)):
        return float(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, Path):
        return str(obj)
    return str(obj)


def save_metrics(metrics: dict[str, Any], path: Path | str) -> None:
    """Persist a dictionary of metrics to JSON cleanly."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2, ensure_ascii=False, default=_json_default)


def load_metrics(path: Path | str) -> dict[str, Any]:
    """Load persisted metrics JSON if present, else return empty dict."""
    p = Path(path)
    if not p.exists():
        return {}
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)
