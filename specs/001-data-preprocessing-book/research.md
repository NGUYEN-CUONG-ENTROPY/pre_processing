# Phase 0 Research & Decisions: Data Preprocessing Jupyter Book

**Feature**: `001-data-preprocessing-book` | **Date**: 2026-12-05

## 1. Public Datasets (Zero-Auth Reproducible Download)

- **Decision (Part a — Tabular)**: Use [`scikit-learn/adult-census-income`](https://huggingface.co/datasets/scikit-learn/adult-census-income) on Hugging Face (32,561 records, 14 features: 6 numeric + 8 categorical, binary target `income`).
  - **Rationale**: Satisfies every rubric constraint natively: $\ge 10$ features (14), $\ge 10{,}000$ rows (32,561), mixed numeric/categorical, $\ge 5\%$ natural missing values (`workclass` 5.64%, `occupation` 5.66% after parsing `"?"` as `NaN`), high-cardinality categorical $>20$ (`native.country` with 41 categories for Binary Encoding), and imbalanced target (~24.1% `>50K` vs 75.9% `<=50K`) for `[Nâng cao]` SMOTE/ADASYN/Random Undersampling. Downloads via Hugging Face `datasets` with zero API credentials.
  - **Alternatives considered**: Credit Card Fraud Detection (Kaggle — no categorical features and 0% missing values natively); Home Credit Default Risk (307K rows, 122 cols — heavier runtime and requires Kaggle auth or unofficial mirror).

- **Decision (Part b — Digital Image)**: Use [`BrandonFors/Plant-Diseases-PlantVillage-Dataset`](https://huggingface.co/datasets/BrandonFors/Plant-Diseases-PlantVillage-Dataset) on Hugging Face (43,456 RGB $256\times 256$ images across 38 classes), deterministically selecting a curated subset of **6–8 classes totaling $\ge 6{,}000$ images** (including both large and smaller classes so the max/min class ratio exceeds $3\times$).
  - **Rationale**: Explicitly recommended in `pre_processing.pdf` ("New Plant Diseases Dataset"). Native RGB $256\times 256$ resolution ensures $32\times 32$, $64\times 64$, and $128\times 128$ resizing are genuine downsampling steps for SSIM/PSNR, and full color channels allow meaningful RGB vs. Grayscale vs. HSV vs. LAB comparisons. Streaming/selecting a curated $\ge 6{,}000$-image subset keeps download size (~80–120 MB) and CPU execution fast and reproducible while exceeding the $\ge 5$ classes and $\ge 5{,}000$ images rubric thresholds.
  - **Alternatives considered**: NIH Chest X-Rays (grayscale only — undermines HSV/LAB color space analysis and very large download); EuroSAT ($64\times 64$ native — would require upscaling for $128\times 128$).

## 2. Python Environment & Jupyter Book Stack

- **Decision**: Python 3.11 virtual environment (`.venv`) managed via `uv`, using **Jupyter Book 1.x (`jupyter-book>=1.0,<2.0`)** with Sphinx/MyST-NB (`_config.yml` + `_toc.yml`), and pinned dependencies exported to `requirements.txt`.
  - **Rationale**: Python 3.11 has mature prebuilt binary wheels on Windows for all required scientific packages (`scipy`, `statsmodels`, `scikit-learn`, `imbalanced-learn`, `opencv-python-headless`, `umap-learn`, `missingno`, `category_encoders`, `imagehash`, `datasets`, `jupyter-book`). Jupyter Book 1.x provides rock-solid `_config.yml` + `_toc.yml` + `ghp-import` / GitHub Actions Pages deployment and clean execution caching (`execute_notebooks: auto` or pre-executed notebooks with `execute_notebooks: "off"` after verified `jupyter nbconvert --execute`).
  - **Alternatives considered**: Python 3.14 (wheel build issues for `numba`/`umap-learn`/`scipy` extensions on Windows); Jupyter Book 2 / MyST CLI (requires Node.js toolchain for some builds).

## 3. Statistical Test Implementations

- **Little's MCAR Test**: Implement standard Little (1988) $\chi^2$ test statistic in `src/stats_utils.py` using missingness pattern grouping with observed-data MLE mean/covariance (via EM / `IterativeImputer` or observed-pattern covariance), reporting $\chi^2$, degrees of freedom $df$, and $p$-value, plus missingness-indicator logistic regression / Mann-Whitney checks to distinguish MAR from MCAR.
- **Imputation Evaluation**: Inject 10% artificial MCAR missingness on originally observed numerical entries (and categorical mode benchmark), compute RMSE per strategy (`Mean`, `Median`, `Mode`, `k-NN` for $k \in \{3,5,10\}$, `MICE` via `IterativeImputer`), and store all results in `imputation_results_df`.
- **Perceptual Hashing (pHash)**: Use `imagehash.phash` (64-bit DCT hash) with Hamming distance threshold ($\le 4$ for near-duplicates, $0$ for exact duplicates) to report exact and near-duplicate rates and deduplicate before splitting.
- **Image Ablation Study**: Evaluate a consistent stratified train/test split using both `LogisticRegression` (or `KNeighborsClassifier`) on flattened/PCA-projected features before and after each stage (raw baseline → resized → best color space → best normalization → augmented training set), recording Accuracy and Macro-F1 at each step.
