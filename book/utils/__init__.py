"""Reusable data-loading and statistical utility modules for the Data Preprocessing Jupyter Book."""

from .data_loader import PROJECT_ROOT, load_adult_census, load_plantvillage_subset
from .stats_utils import compute_vif, jaccard_matrix, littles_mcar_test, load_metrics, save_metrics

__all__ = [
    "PROJECT_ROOT",
    "load_adult_census",
    "load_plantvillage_subset",
    "littles_mcar_test",
    "compute_vif",
    "jaccard_matrix",
    "save_metrics",
    "load_metrics",
]
