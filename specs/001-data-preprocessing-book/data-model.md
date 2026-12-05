# Data Model & Artifact Contracts: Data Preprocessing Jupyter Book

**Feature**: `001-data-preprocessing-book` | **Date**: 2026-12-05

## 1. Entities & Data Schemas

### `AdultCensusDataset` (Tabular — Part a)
- **Source**: Hugging Face `scikit-learn/adult-census-income` (`train` split)
- **Local Cache**: `data/raw/adult_census.csv` (gitignored)
- **Processed Output**: `data/processed/adult_preprocessed.parquet` (gitignored)
- **Constraints**:
  - `row_count`: $\ge 10{,}000$ (actual: 32,561)
  - `feature_count`: $\ge 10$ (actual: 14 features + 1 binary target `income`)
  - `numerical_features` (6): `age`, `fnlwgt`, `education.num`, `capital.gain`, `capital.loss`, `hours.per.week`
  - `categorical_features` (8): `workclass`, `education`, `marital.status`, `occupation`, `relationship`, `race`, `sex`, `native.country`
  - `missing_values`: `"?"` strings stripped and coerced to `np.nan`; `workclass` (~5.64%) and `occupation` (~5.66%) satisfy $\ge 5\%$ missingness threshold
  - `high_cardinality_feature`: `native.country` (41 distinct non-null categories $> 20$)
  - `target`: `income` mapped to `{0: "<=50K", 1: ">50K"}` (~24.1% positive class)

### `PlantVillageSubset` (Digital Image — Part b)
- **Source**: Hugging Face `BrandonFors/Plant-Diseases-PlantVillage-Dataset` (`train` split, streamed & filtered deterministically)
- **Local Cache**: `data/raw/plantvillage_subset/` (class folders of PNG/JPG + `metadata.csv`, gitignored)
- **Processed Output**: `data/processed/plantvillage_dedup_metadata.csv` (gitignored)
- **Constraints**:
  - `num_classes`: $\ge 5$ (selected: 6 distinct plant leaf disease/healthy classes)
  - `num_images`: $\ge 5{,}000$ (target: ~6,500–7,500 RGB images)
  - `imbalance_ratio`: $\max(\text{class count}) / \min(\text{class count}) > 3.0$ so class-imbalance detection triggers naturally
  - `image_resolution`: $256 \times 256 \times 3$ uint8 RGB
  - `metadata_columns`: `image_id`, `filepath`, `label_idx`, `label_name`, `phash`, `width`, `height`, `mean_intensity`, `std_intensity`

### `MetricRegistry` (Cross-Chapter Audit Artifacts)
- **Local Artifacts**: `data/processed/metrics_tabular.json` and `data/processed/metrics_image.json` (gitignored runtime exports; key values also printed in notebook outputs and summarized in `book/report.md`).
- **Required Keys**:
  - Tabular: `normality_tests`, `high_corr_pairs`, `littles_mcar`, `imputation_rmse`, `outlier_summary`, `outlier_jaccard`, `outlier_ks`, `scaling_levene`, `encoding_vif`, `feature_selection_cv_f1`, `imbalance_metrics`.
  - Image: `channel_stats`, `class_imbalance_ratio`, `phash_duplicates`, `resize_ssim_psnr`, `colorspace_pca_var`, `norm_ks_tests`, `ablation_scores`, `pca_variance_thresholds`, `edge_density_anova`.

## 2. Reusable Helper Modules (`book/utils/`)

- `book/utils/data_loader.py`:
  - `load_adult_census(raw_dir="data/raw") -> pd.DataFrame`
  - `load_plantvillage_subset(raw_dir="data/raw", target_classes=None, max_per_class=None, seed=42) -> pd.DataFrame`
- `book/utils/stats_utils.py`:
  - `littles_mcar_test(df: pd.DataFrame) -> dict` (returns `chi2`, `df`, `p_value`, `n_patterns`)
  - `compute_vif(X: pd.DataFrame) -> pd.DataFrame`
  - `jaccard_matrix(mask_dict: dict[str, np.ndarray]) -> pd.DataFrame`
  - `save_metrics(metrics: dict, path: str) -> None`
