# Tasks: Data Preprocessing Jupyter Book (Tabular & Digital Image)

**Input**: Design documents from `specs/001-data-preprocessing-book/`  
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Maps to user stories from `spec.md` (`[US1]` Tabular, `[US2]` Digital Image, `[US3]` Report & Jupyter Book)
- Every task includes exact file paths and corresponds to a verified, granular Git commit milestone.

---

## Phase 1: Setup (Environment & Repository Skeleton)

**Purpose**: Initialize Python 3.11 virtual environment, install pinned dependencies, and configure Jupyter Book metadata.

- [X] T001 Create Python 3.11 virtual environment `.venv` via `uv`, install all required packages, and export exact pinned versions to `requirements.txt`
- [X] T002 [P] Create Jupyter Book configuration in `book/_config.yml` and table of contents in `book/_toc.yml`
- [X] T003 [P] Create GitHub Pages automated build & deploy workflow in `.github/workflows/deploy-book.yml`

---

## Phase 2: Foundational (Reusable Data Loaders & Statistical Utilities)

**Purpose**: Build and verify the core helper modules that all four notebooks depend on (blocks US1 and US2).

- [X] T004 Create package initializer `book/utils/__init__.py` and implement reproducible Hugging Face loaders (`load_adult_census`, `load_plantvillage_subset`) in `book/utils/data_loader.py` satisfying `data-model.md` (`AdultCensusDataset.row_count`, `AdultCensusDataset.missing_values`, `AdultCensusDataset.high_cardinality_feature`, `PlantVillageSubset.num_classes`, `PlantVillageSubset.num_images`, `PlantVillageSubset.imbalance_ratio`)
- [X] T005 [P] Implement statistical and evaluation helpers (`littles_mcar_test`, `compute_vif`, `jaccard_matrix`, `save_metrics`) in `book/utils/stats_utils.py` supporting `data-model.md` (`MetricRegistry`)
- [X] T006 Verify `book/utils/data_loader.py` end-to-end by downloading and caching both datasets under gitignored `data/raw/` and asserting all schema/missingness/imbalance constraints

**Checkpoint**: Both datasets cached reproducibly and helper utilities verified.

---

## Phase 3: User Story 1 - Tabular Data EDA & Preprocessing Pipeline (Priority: P1)

**Goal**: Deliver complete statistical EDA and quantitative preprocessing (including `[Nâng cao]` Class Imbalance) on `AdultCensusDataset` in academic Vietnamese with 3-cell cadence.

**Independent Test**: Execute `book/01_EDA_tabular.ipynb` and `book/02_preprocessing_tabular.ipynb` via `jupyter nbconvert --execute --inplace` with zero errors and verify `data/processed/metrics_tabular.json` contains all required metrics.

- [X] T007 [US1] Author and execute `book/01_EDA_tabular.ipynb` covering dataset overview, normality testing (D'Agostino-Pearson for $n > 5000$ + Shapiro-Wilk subsample check), Pearson & Spearman correlation heatmaps with multicollinearity detection ($|r| > 0.9$), `missingno` matrix visualization, Little's MCAR test, and MCAR/MAR/MNAR classification
- [X] T008 [US1] Author Part 1 of `book/02_preprocessing_tabular.ipynb`: controlled imputation comparison (Mean, Median, Mode, k-NN $k \in \{3,5,10\}$, MICE) via 10% artificial MCAR RMSE and outlier detection comparison (IQR/Z-score, Isolation Forest `contamination` $\in \{0.01,0.05,0.1\}$, LOF `n_neighbors` $\in \{10,20,50\}$, DBSCAN) with Jaccard overlap and KS-test distribution impact
- [X] T009 [US1] Author Part 2 of `book/02_preprocessing_tabular.ipynb`: scaling with Levene's test & violin plots (Min-Max, Z-score, Robust, Quantile Transform), advanced categorical encoding (One-Hot, Ordinal, CV Target Encoding, Binary Encoding on `native.country`, Frequency Encoding) with VIF analysis, 3-tier feature selection & reduction (ANOVA/Chi2/MI, RF/GB + RFECV, PCA/t-SNE/UMAP) with 5-fold CV F1-score curves, and `[Nâng cao]` class imbalance resampling (SMOTE, ADASYN, Random Undersampling) evaluated strictly on untouched test split
- [X] T010 [US1] Execute `book/02_preprocessing_tabular.ipynb` end-to-end, verify zero runtime errors, and validate all saved metrics in `data/processed/metrics_tabular.json`

**Checkpoint**: User Story 1 (Part a — Tabular Data) complete and independently verified.

---

## Phase 4: User Story 2 - Digital Image EDA, Preprocessing & Ablation Study (Priority: P2)

**Goal**: Deliver complete statistical EDA, controlled preprocessing with k-NN/Logistic Regression ablation study, and both `[Nâng cao]` sections (PCA + Edge Detection ANOVA) on `PlantVillageSubset` in academic Vietnamese with 3-cell cadence.

**Independent Test**: Execute `book/04_EDA_image.ipynb` and `book/05_preprocessing_image.ipynb` via `jupyter nbconvert --execute --inplace` with zero errors and verify `data/processed/metrics_image.json` contains all required metrics.

- [X] T011 [US2] Author and execute `book/04_EDA_image.ipynb` covering per-channel RGB pixel histograms & KDEs, class imbalance ratio analysis ($>3\times$ detection), perceptual hash (pHash) duplicate/near-duplicate detection and deduplication (persisting `data/processed/plantvillage_dedup_metadata.csv`), and per-class brightness/contrast grouped boxplots
- [X] T012 [US2] Author Part 1 of `book/05_preprocessing_image.ipynb`: resizing across $32\times 32$, $64\times 64$, $128\times 128$ with SSIM & PSNR curves, color space conversion comparison (RGB, Grayscale, HSV, LAB) via 50-component PCA explained variance, 4 normalization schemes (Min-Max $[0,1]$, $[-1,1]$, global Z-score, per-channel Z-score) with KS tests, and $\ge 5$-transform data augmentation pipeline with t-SNE comparison
- [X] T013 [US2] Author Part 2 of `book/05_preprocessing_image.ipynb`: quantitative ablation study (k-NN and Logistic Regression before/after each preprocessing stage), `[Nâng cao]` full-dataset PCA (scree plot, 90%/95%/99% thresholds, 2D/3D PCA & t-SNE), and `[Nâng cao]` Sobel, Prewitt, and Canny edge detection ($\ge 2$ hyperparameter sets each) with per-class Edge Density and one-way ANOVA
- [X] T014 [US2] Execute `book/05_preprocessing_image.ipynb` end-to-end, verify zero runtime errors, and validate all saved metrics in `data/processed/metrics_image.json`

**Checkpoint**: User Story 2 (Part b — Digital Image Data) complete and independently verified.

---

## Phase 5: User Story 3 - Comparative Report, Book Assembly & Submission Polish (Priority: P3)

**Goal**: Synthesize all quantitative results into academic Vietnamese introductory and comparative report chapters, complete `README.md`, build the Jupyter Book cleanly, and verify Git hygiene.

**Independent Test**: Run `jupyter-book build book/` with zero errors and verify `book/_build/html/index.html` renders all chapters, tables, math formulas, and plots.

- [X] T015 [P] [US3] Author Vietnamese book introduction and navigation overview in `book/index.md`
- [X] T016 [US3] Author comprehensive comparative report and critical discussion chapters in `book/report.md` citing exact quantitative results from `data/processed/metrics_tabular.json` and `data/processed/metrics_image.json`
- [X] T017 [P] [US3] Author complete repository documentation in `README.md` (Student: Nguyễn Tiến Cường, MSSV: 24127337, dataset descriptions & public HF links, environment setup, Jupyter Book build & GitHub Pages deployment instructions)
- [X] T018 [US3] Run full `jupyter-book build book/` verification, inspect build output for zero errors/warnings, and verify `git status` and `git log` cleanliness

---

## Phase 6: Peer-Review Remediation (`FR-009` – `FR-013`)

**Purpose**: Address every methodological, statistical, terminology, doc/code alignment, and cross-platform finding from the peer review while preserving strict zero-leakage and SDD traceability.

- [X] T019 [P] [US3] Update `book/utils/stats_utils.py` (`chi2.sf` and `log10_p` in `littles_mcar_test`), rewrite `requirements.txt` as UTF-8 without BOM with `; sys_platform == "win32"` markers for `pywinpty`/`colorama`, and update `README.md` with cross-platform setup commands, constructed-imbalance wording, `tái lập`, and consistent English number formatting
- [X] T020 [US1] Refine and re-execute `book/01_EDA_tabular.ipynb` (display `chi2.sf` and `log10_p`, state numeric-across-categorical adaptation, soften MAR/MNAR claims, fix `ước lượng hiệp phương sai`, print relative path, strip execution metadata)
- [X] T021 [US1] Refine and re-execute `book/02_preprocessing_tabular.ipynb` (fix imputation commentary `k-NN (k=3)` highest RMSE & weak correlation note; clarify KS subset non-independence & tail blindness; clarify linear variance-ratio tautology & Robust Levene; add in-fold MI selection & end-to-end recommended pipeline benchmark; print relative path; strip execution metadata)
- [X] T022 [US2] Refine and re-execute `book/04_EDA_image.ipynb` (fix 60 vs 40 pixel comment, state constructed `4.5x` imbalance, state `pHash` rotation/flip limitations, standardize `tái lập` and `ảnh sau khi lọc trùng`, print relative path, strip execution metadata)
- [X] T023 [US2] Upgrade and re-execute `book/05_preprocessing_image.ipynb` (justify `64x64` by compute/dimensionality trade-off; upgrade §4.5 Ablation Study to **all 6,236 deduplicated images with 5-fold Stratified CV (`mean ± std`)** including explicit **RGB, HSV, and CIE LAB** stages; calibrate Sobel `k=5` threshold and report exact ANOVA `log10_p` & species/outline caveat; align Augmentation, Sobel, and PCA §4.6 prose with code; print relative path; strip execution metadata)
- [X] T024 [US3] Update `book/index.md` and `book/report.md` with all updated metrics from `T020`–`T023`, exact ANOVA p-values, calibrated statistical claims, and standardized academic Vietnamese terminology
- [X] T025 [US3] Run full automated audit (zero runtime/stderr/HTML-math/table errors, zero absolute `D:\` paths in outputs, zero date strings, clean `jupyter-book build book/`)
- [X] T026 [US3] Mark `T019`–`T026` complete in `specs/001-data-preprocessing-book/tasks.md` and push all verified commits to `origin/main`

---

## Dependencies & Execution Order

- **Phase 1 (Setup)** → **Phase 2 (Foundational)** → **Phase 3 (US1: Tabular)** & **Phase 4 (US2: Digital Image)** → **Phase 5 (US3: Report & Book Build)**.
- Every completed task (or tightly coupled pair) is verified and committed with a descriptive conventional commit message (`chore(...)`, `feat(data)`, `feat(tabular)`, `feat(image)`, `docs(report)`, etc.) to satisfy Constitution Principle VI.
