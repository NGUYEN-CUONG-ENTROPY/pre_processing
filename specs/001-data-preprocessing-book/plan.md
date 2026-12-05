# Implementation Plan: Data Preprocessing Jupyter Book (Tabular & Digital Image)

**Branch**: `001-data-preprocessing-book` | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/001-data-preprocessing-book/spec.md`

## Summary

Build a single, reproducible **Jupyter Book** in Vietnamese for Student **Nguyễn Tiến Cường (MSSV: 24127337)** covering **Part (a): Tabular Data** (`scikit-learn/adult-census-income`) and **Part (b): Digital Image Data** (`BrandonFors/Plant-Diseases-PlantVillage-Dataset`), including all **`[Nâng cao]` (Advanced)** bonus analyses, backed by reusable Python helper modules (`src/`), comparative report chapters (`book/report.md`), GitHub Pages deployment automation, and a granular Git commit history.

## Technical Context

**Language/Version**: Python 3.11 (via `uv` virtual environment `.venv`)  
**Primary Dependencies**: `numpy`, `pandas`, `matplotlib`, `seaborn`, `scikit-learn`, `scipy`, `statsmodels`, `missingno`, `imbalanced-learn`, `category_encoders`, `umap-learn`, `opencv-python-headless`, `Pillow`, `imagehash`, `scikit-image`, `datasets`, `jupyter`, `nbconvert`, `nbformat`, `jupyter-book>=1.0,<2.0`, `ghp-import`  
**Storage**: Local gitignored cache under `data/raw/` and `data/processed/`; reproducible downloads from Hugging Face Hub  
**Testing**: End-to-end deterministic notebook execution (`jupyter nbconvert --execute --inplace`), schema/metric assertions inside notebooks and helper scripts, and full `jupyter-book build book/` validation  
**Target Platform**: Windows local build + static HTML hosted on GitHub Pages  
**Project Type**: Data science / Jupyter Book educational & analytical publication  
**Performance Goals**: Each notebook executes end-to-end in under ~3–5 minutes on CPU while maintaining full statistical rigor on $\ge 10{,}000$ tabular rows and $\ge 5{,}000$ RGB images  
**Constraints**: Zero raw datasets in Git; zero data leakage; fixed `RANDOM_STATE = 42`; every preprocessing step follows the 3-cell Markdown(Theory+Math) → Code(Metrics in variables) → Markdown(Analysis) cadence in Vietnamese; granular atomic Git commits  
**Scale/Scope**: 2 helper modules (`src/`), 4 executed Jupyter notebooks (`book/01_EDA_tabular.ipynb`, `book/02_preprocessing_tabular.ipynb`, `book/04_EDA_image.ipynb`, `book/05_preprocessing_image.ipynb`), 2 Markdown chapters (`book/index.md`, `book/report.md`), Jupyter Book config, GitHub Pages workflow, `README.md`, `requirements.txt`

## Constitution Check

*GATE: Checked against `.specify/memory/constitution.md` (v1.0.0).*

- **I. Statistical Rigor & Quantitative Justification**: PASS — Every technique computes and stores required test statistics/metrics in named variables (`data-model.md`).
- **II. Structured Pedagogical Notebook Format**: PASS — All notebooks enforce the 3-cell Theory/Math → Code → Analysis cadence in academic Vietnamese.
- **III. Zero-Leakage Reproducibility**: PASS — Fixed `RANDOM_STATE = 42`; all scalers, encoders, imputers, PCA, and SMOTE/ADASYN/RUS fit strictly inside training splits/CV folds; pHash deduplication occurs before image train/test split.
- **IV. Clean End-to-End Execution & Single-Book Delivery**: PASS — Reproducible HF loaders, gitignored `data/`, verified `nbconvert --execute`, and single `jupyter-book build book/`.
- **V. Full Rubric & Advanced Bonus Coverage**: PASS — All core + `[Nâng cao]` items for Tabular and Digital Image + comparative `report.md`.
- **VI. Spec-Driven Development & Granular Git Commit History**: PASS — Strict 6-gate lifecycle with atomic commits per milestone.

## Project Structure

### Documentation (this feature)

```text
specs/001-data-preprocessing-book/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 research & dataset verification
├── data-model.md        # Entities, schemas, and MetricRegistry
├── quickstart.md        # Environment setup and end-to-end validation commands
├── checklists/
│   └── requirements.md  # Spec quality validation checklist
└── tasks.md             # Phase 2 atomic task breakdown (/speckit-tasks)
```

### Repository Layout

```text
pre_processing/
├── .github/
│   └── workflows/
│       └── deploy-book.yml           # Automated GitHub Pages deployment
├── .gitignore
├── README.md                         # Student info (Nguyễn Tiến Cường, 24127337), datasets, setup & build
├── requirements.txt                  # Pinned Python 3.11 dependencies
├── book/
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── data_loader.py            # Reproducible HF download & caching for Adult & PlantVillage
│   │   └── stats_utils.py            # Little's MCAR test, VIF, Jaccard matrix, metric persistence
│   ├── _config.yml                   # Jupyter Book metadata & execution settings
│   ├── _toc.yml                      # Table of Contents
│   ├── index.md                      # Introduction & overview (Vietnamese)
│   ├── 01_EDA_tabular.ipynb          # Part (a) Tabular statistical EDA
│   ├── 02_preprocessing_tabular.ipynb # Part (a) Tabular preprocessing + [Nâng cao] Imbalance
│   ├── 04_EDA_image.ipynb            # Part (b) Digital Image statistical EDA
│   ├── 05_preprocessing_image.ipynb  # Part (b) Digital Image preprocessing + Ablation + [Nâng cao] PCA & Edges
│   └── report.md                     # Comparative report, cross-modality synthesis & critical discussion
└── data/                             # Gitignored; populated reproducibly at runtime
    ├── raw/
    └── processed/
```

**Structure Decision**: Matches the recommended repository layout from `pre_processing.pdf` while adding a clean `src/` module for reusable, testable data-loading and statistical utilities, and `.github/workflows/deploy-book.yml` for one-click GitHub Pages publishing.

## Complexity Tracking

No constitution violations; no extra complexity exemptions needed.

## Peer-Review Remediation Design (`FR-009` – `FR-013`)

1. **Image Ablation Upgrade (`book/05_preprocessing_image.ipynb`)**:
   - Load all 6,236 deduplicated images at $32\times 32$ and $64\times 64$ (compact `float32` / `uint8`) and run **5-fold Stratified Cross-Validation** (`StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`) across **7 explicit stages**:
     - `0. Baseline (32x32 Gray, raw)`
     - `1. + Resize 64x64 (Gray)`
     - `2a. + Color Space: RGB (64x64)`
     - `2b. + Color Space: HSV (64x64)`
     - `2c. + Color Space: CIE LAB (64x64)`
     - `3. + Best Color Space + Per-channel Z-score (fit per fold)`
     - `4. + Data Augmentation (fit on train fold only)`
   - Report `mean ± std` for LR Accuracy, LR F1-macro, k-NN Accuracy, and k-NN F1-macro across all 5 folds.
2. **Tabular Fair Comparison & End-to-End Pipeline (`book/02_preprocessing_tabular.ipynb`)**:
   - Run in-fold Mutual Information ranking inside 5-fold CV for the curve, and evaluate the **complete recommended end-to-end pipeline** (`Drop(education) -> Mode(cat) -> Train-fit QuantileTransformer(normal) -> Train-fit TargetEncoding -> Train-fit MI Top-10 -> Train-only SMOTE`) vs. Baseline on the exact same 80/20 split with `RandomForestClassifier` and `LogisticRegression`.
   - Correct imputation commentary (`k-NN (k=3)` has highest RMSE `1.1024`; MICE's marginal `0.01` lead over Mean reflects weak numeric correlations max $|r| \approx 0.15$; real dataset missingness is strictly in categorical columns).
3. **Statistical Precision & Calibration**:
   - Update `book/utils/stats_utils.py` `littles_mcar_test` to compute `p_value = float(stats.chi2.sf(d2, df=dof))` and `log10_p = float(stats.chi2.logsf(d2, df=dof) / np.log(10.0))`.
   - Calibrate Sobel `ksize=5` threshold (`thr=550.0` for 5×5 Sobel gradient scale) so edge density is realistic (~15–30% instead of 85%), and compute exact `log10_p` via `stats.f.logsf` for every edge detector.
4. **Vietnamese Academic Terminology & Cross-Platform Cleanup**:
   - Standardize terminology (`tái lập`, `ngăn chặn rò rỉ`, `phù hợp với / gợi ý`, `ước lượng hiệp phương sai`, `ảnh sau khi lọc trùng`), English number formatting (`32,561`, `6,250`, `5.64%`), BOM-free cross-platform `requirements.txt`, Linux/macOS + PowerShell commands in `README.md`, and relative paths in all notebook `print(...)` outputs.
