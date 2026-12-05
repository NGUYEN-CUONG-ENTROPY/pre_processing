# Feature Specification: Data Preprocessing Jupyter Book (Tabular & Digital Image)

**Feature Branch**: `001-data-preprocessing-book`

**Status**: Approved

**Input**: User description: "Complete the Data Mining and Applications Data Preprocessing project for Student Nguyễn Tiến Cường (MSSV: 24127337) covering Part (a) Tabular Data (Adult Census Income) and Part (b) Digital Image Data (PlantVillage / New Plant Diseases Dataset), including all [Advanced] bonus sections, written in Vietnamese as a single Jupyter Book publishable on GitHub Pages, with granular Git commit history and strict Spec Kit governance."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Tabular Data Statistical EDA & Preprocessing Pipeline (Priority: P1)

As a student and instructor reviewing Part (a), I can inspect an end-to-end statistical EDA and controlled preprocessing pipeline on the Adult Census Income dataset (48,842 records, 14 mixed numerical/categorical features, >=5% missing values on at least one feature, high-cardinality feature >20 categories, imbalanced target), with every technique accompanied by theoretical explanation, mathematical formulas, quantitative evaluation, and critical interpretation in Vietnamese.

**Why this priority**: Part (a) accounts for 30% of the total project grade and establishes the statistical rigor, reproducibility, and notebook cadence used throughout the book.

**Independent Test**: Execute the tabular EDA and preprocessing chapters end-to-end on the freshly downloaded Adult Census Income dataset and verify zero runtime errors, all statistical test outputs and metrics printed and stored in named variables, and all required plots rendered.

**Acceptance Scenarios**:

1. **Given** the raw Adult Census Income dataset downloaded from a public repository, **When** the Tabular EDA chapter runs, **Then** it performs normality tests (Shapiro-Wilk or D'Agostino-Pearson based on sample size), renders Pearson & Spearman correlation heatmaps flagging strong multicollinearity ($|r| > 0.9$), visualizes missingness with a missing data matrix, executes Little's MCAR test, and classifies missingness mechanisms (MCAR/MAR/MNAR).
2. **Given** the analyzed tabular dataset, **When** the Tabular Preprocessing chapter runs, **Then** it compares 5 imputation strategies (Mean, Median, Mode, k-NN with $k \in \{3, 5, 10\}$, MICE) via RMSE on 10% artificially injected MCAR missingness; compares 4 outlier detection methods (IQR & Z-score, Isolation Forest with contamination $\in \{0.01, 0.05, 0.1\}$, LOF with `n_neighbors` $\in \{10, 20, 50\}$, DBSCAN) with outlier rates, Jaccard overlap, and KS-test distribution impact; compares 4 scalers (Min-Max, Z-score, Robust, Quantile Transform) with Levene's test and violin plots; compares 5 categorical encodings (One-Hot, Ordinal, CV Target Encoding, Binary Encoding for high-cardinality $>20$, Frequency Encoding) with VIF / explained variance analysis; and evaluates 3 feature selection/reduction tiers (statistical filters, RF/GB importance + RFECV, PCA/t-SNE/UMAP) via 5-fold CV F1-score curves.
3. **Given** the imbalanced binary target, **When** the `[Nâng cao]` Class Imbalance section runs, **Then** SMOTE, ADASYN, and Random Undersampling are applied strictly inside the training split, evaluated on an untouched test split with Precision, Recall, F1-macro, and AUC-ROC, and accompanied by a clear explanation of why resampling before splitting causes data leakage.

---

### User Story 2 - Digital Image Statistical EDA, Preprocessing & Ablation Study (Priority: P2)

As a student and instructor reviewing Part (b), I can inspect a comprehensive statistical EDA, controlled image preprocessing pipeline, and classifier ablation study on the PlantVillage / New Plant Diseases RGB dataset (>=5 classes, >=5,000 images, original resolution >=256x256), including all `[Nâng cao]` PCA and edge-detection analyses in Vietnamese.

**Why this priority**: Part (b) accounts for 30% of the total project grade and demonstrates statistical and visual preprocessing rigor on unstructured visual data.

**Independent Test**: Execute the image EDA and preprocessing chapters end-to-end on the reproducibly downloaded PlantVillage subset and verify zero runtime errors, all quantitative metrics (pHash duplicate rate, class imbalance ratio, SSIM/PSNR, PCA explained variance, KS test p-values, ablation classification scores, edge density ANOVA) printed and stored in variables, and all visualizations rendered.

**Acceptance Scenarios**:

1. **Given** the reproducibly downloaded PlantVillage RGB subset (>=5 classes, >=5,000 images), **When** the Image EDA chapter runs, **Then** it computes and visualizes per-channel pixel intensity histograms and KDEs, evaluates class imbalance (flagging any class $>3\times$ the smallest class), detects and handles duplicate/near-duplicate images via perceptual hashing (pHash), and plots per-class global brightness/contrast (mean intensity & std) via grouped boxplots.
2. **Given** the deduplicated image dataset, **When** the Image Preprocessing chapter runs, **Then** it evaluates resizing across at least 3 resolutions ($32\times 32$, $64\times 64$, $128\times 128$) using SSIM and PSNR curves; compares at least 3 color spaces (RGB, Grayscale, HSV, LAB) via 50-component PCA explained variance; compares 4 normalization methods (Min-Max $[0,1]$, Min-Max $[-1,1]$, global Z-score, per-channel Z-score) via Kolmogorov-Smirnov (KS) tests; implements a >=5-transform data augmentation pipeline with t-SNE distribution comparison; and runs a quantitative ablation study using k-NN / Logistic Regression before and after each preprocessing stage.
3. **Given** the image feature space, **When** the two `[Nâng cao]` sections run, **Then** full-dataset PCA produces a scree plot identifying components needed for 90%, 95%, and 99% variance alongside 2D/3D PCA and t-SNE scatter plots, AND Sobel, Prewitt, and Canny edge detectors (each with >=2 hyperparameter sets) compute per-class Edge Density tested for class separability via one-way ANOVA.

---

### User Story 3 - Comparative Report, Single Jupyter Book & Reproducible Submission (Priority: P3)

As an instructor grading the final submission and conducting the oral defense, I can navigate a single published Jupyter Book built cleanly from a well-structured personal GitHub repository containing complete Vietnamese comparative report chapters, full student metadata, reproducible environment setup instructions, and a transparent commit history.

**Why this priority**: Code quality, repository/book structure, README, and comparative report chapters represent 40% of the total project grade and are critical for the oral defense.

**Independent Test**: Build the Jupyter Book from scratch in a clean environment (`jupyter-book build book/`), verify zero build/execution errors, verify all chapters and comparative tables appear in the rendered HTML, and verify Git history reflects granular, logical milestones.

**Acceptance Scenarios**:

1. **Given** the completed notebooks and markdown chapters, **When** the Jupyter Book is built, **Then** `index.md`, all four analysis chapters, and `report.md` compile into a navigable static HTML book with zero broken references or runtime errors.
2. **Given** the repository root, **When** an evaluator opens `README.md`, **Then** it clearly lists Student Name (`Nguyễn Tiến Cường`), Student ID (`24127337`), dataset descriptions and public Hugging Face/Kaggle links, environment setup, and book build commands.
3. **Given** the repository Git log, **When** an evaluator inspects commit history, **Then** commits cleanly trace Spec Kit governance, environment setup, helper utilities, individual EDA and preprocessing milestones, report writing, and book build verification.

---

### Edge Cases

- **Missing value sentinel strings**: In Adult Census Income, missing values may be encoded as `"?"` or `" ?"` rather than `NaN`; the loader MUST normalize whitespace and convert `"?"` to `NaN` so missingness rates (>=5% on `workclass` and `occupation`) are accurately detected.
- **High-dimensional computation time**: Full-dataset LOF, DBSCAN, MICE, t-SNE, UMAP, and image PCA/t-SNE can be computationally heavy; stratified subsampling (with fixed `RANDOM_STATE = 42` and explicit documentation) MAY be used where necessary for visualization or quadratic-complexity algorithms while keeping core statistics on the full dataset.
- **Per-channel KS test sensitivity**: With very large pixel counts, KS tests can yield $p \approx 0$ even for tiny shifts; the analysis MUST discuss both statistical significance ($p$-value) and practical effect size ($D$-statistic).
- **Near-duplicate image leakage**: Duplicate/near-duplicate images detected via pHash MUST be removed prior to train/test splitting for the ablation study so test accuracy is not artificially inflated.
- **Network / dataset caching**: Datasets downloaded from Hugging Face MUST be cached under `data/raw/` (gitignored) so repeated notebook runs do not re-download unnecessarily.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST reproducibly download and prepare the Adult Census Income dataset (>=10 features, >=10,000 rows, mixed numeric/categorical, >=5% missing values on at least one feature, >20 unique categories on at least one feature) without committing raw data to Git.
- **FR-002**: System MUST perform full Tabular EDA: normality testing (Shapiro-Wilk for $n \le 5000$ or D'Agostino-Pearson for $n > 5000$), Pearson and Spearman correlation heatmaps with multicollinearity detection ($|r| > 0.9$), `missingno` matrix visualization, Little's MCAR test, and MCAR/MAR/MNAR classification.
- **FR-003**: System MUST implement and quantitatively evaluate all required Tabular preprocessing methods: 5 imputation strategies (Mean, Median, Mode, k-NN $k \in \{3,5,10\}$, MICE) via 10% artificial MCAR RMSE; 4 outlier detectors (IQR/Z-score, Isolation Forest, LOF, DBSCAN) via outlier rate, Jaccard overlap, and KS test; 4 scalers (Min-Max, Z-score, Robust, Quantile) via Levene's test and violin plots; 5 categorical encoders (One-Hot, Ordinal, CV Target, Binary, Frequency) via VIF/variance analysis; 3 feature selection/reduction tiers via 5-fold CV F1-score curves; and `[Nâng cao]` class imbalance resampling (SMOTE, ADASYN, Random Undersampling) evaluated strictly on an untouched test split.
- **FR-004**: System MUST reproducibly download and prepare a PlantVillage / New Plant Diseases RGB subset (>=5 classes, >=5,000 images, original resolution >=256x256) without committing raw images to Git.
- **FR-005**: System MUST perform full Digital Image EDA: per-channel pixel intensity histograms and KDEs, class imbalance analysis (flagging >3x ratio), perceptual hash (pHash) duplicate/near-duplicate detection and removal, and per-class brightness/contrast boxplots.
- **FR-006**: System MUST implement and quantitatively evaluate all required Image preprocessing methods with a k-NN / Logistic Regression ablation study: resizing across >=3 sizes ($32\times 32$, $64\times 64$, $128\times 128$) with SSIM & PSNR curves; color space comparison (>=3 among RGB, Grayscale, HSV, LAB) via 50-component PCA explained variance; 4 normalization schemes with KS tests; >=5-transform augmentation pipeline with t-SNE comparison; `[Nâng cao]` full-dataset PCA (scree plot, 90%/95%/99% variance thresholds, 2D/3D PCA & t-SNE); and `[Nâng cao]` Sobel, Prewitt, and Canny edge detection (>=2 hyperparameter sets each) with per-class Edge Density and one-way ANOVA.
- **FR-007**: Every preprocessing technique across all notebooks MUST follow the 3-cell pedagogical structure (Theory & LaTeX formula Markdown → Executable Python code storing numeric results in named variables → Quantitative Analysis Markdown) written in academic Vietnamese.
- **FR-008**: System MUST assemble a complete Jupyter Book (`book/index.md`, `book/01_EDA_tabular.ipynb`, `book/02_preprocessing_tabular.ipynb`, `book/04_EDA_image.ipynb`, `book/05_preprocessing_image.ipynb`, `book/report.md`) with `README.md` (including `Nguyễn Tiến Cường`, `24127337`), `requirements.txt`, and GitHub Pages deployment readiness.
- **FR-009 (Ablation Rigor — Color Spaces & Full-Dataset CV)**: The image ablation study MUST evaluate **Grayscale, RGB, HSV, and CIE LAB** explicitly (proving whether LAB outperforms RGB and HSV rather than only beating Grayscale) using **5-fold Stratified Cross-Validation on all 6,236 deduplicated images**, reporting `mean ± std` Accuracy and Macro-F1 for both Logistic Regression and k-NN.
- **FR-010 (Like-for-Like Tabular Evaluation & End-to-End Pipeline)**: Tabular feature selection and encoding comparisons MUST use matched models and in-fold feature ranking (zero selection leakage), and the notebook MUST execute and quantitatively evaluate the **complete recommended end-to-end tabular pipeline** on an untouched test split (explicitly distinguishing synthetic numeric imputation benchmarks from real categorical missingness).
- **FR-011 (Statistical Precision & Calibration)**: All statistical interpretations MUST avoid overclaiming: Little's MCAR test MUST use `chi2.sf` / `log10(p)` (preventing `0.0e+00` underflow), document its numeric-across-categorical adaptation, and frame MAR as *consistent with / suggested by* observed covariates rather than *proven*; KS test limitations (non-independence of subset comparisons, tail insensitivity, discrete pixels) and linear variance-ratio tautologies MUST be explicitly acknowledged; Sobel `k=5` threshold MUST be properly calibrated and exact ANOVA p-values / `log10(p)` reported per detector; PlantVillage `4.5x` imbalance MUST be described as *constructed via sampling quotas* (not natural), `64×64` justified by compute/dimensionality trade-off (not a mathematical elbow), and `pHash` rotation/flip limitations stated honestly.
- **FR-012 (Doc/Code Alignment & Academic Vietnamese Style)**: All prose parameters (augmentation ranges, Sobel thresholds, pixel sample counts, PCA variance percentages, pp vs. %, ablation deltas with explicit baselines) MUST match code verbatim; academic Vietnamese terms MUST be standardized (`tái lập` instead of `tái sản xuất`, `ngăn chặn rò rỉ`, `bác bỏ H₀ ở mức α = 0.05`, `ước lượng hiệp phương sai`, `ảnh sau khi lọc trùng`) with consistent English-style number formatting (`32,561` and `5.64%`).
- **FR-013 (Cross-Platform Hygiene)**: `requirements.txt` MUST be UTF-8 without BOM and guard Windows-only packages (`pywinpty`, `colorama`) with `; sys_platform == "win32"`; `README.md` MUST include both PowerShell and Bash/macOS/Linux setup commands; notebook outputs MUST print relative paths rather than machine-specific absolute paths (`D:\...`).

### Key Entities

- **Tabular Dataset (`AdultCensusDataset`)**: 48,842 records, 14 features (6 numerical, 8 categorical) + binary income target (`<=50K`, `>50K`), with natural missingness >=5% in `workclass` and `occupation`, and high cardinality (41 categories) in `native-country`.
- **Image Dataset (`PlantVillageSubset`)**: RGB leaf images ($256\times 256$), >=5 classes (e.g., 8–10 selected disease/healthy classes totaling >=6,000–10,000 images including natural class imbalance >3x), with class labels and perceptual hashes.
- **Evaluation Record (`MetricRegistry`)**: Named Python variables and summary tables persisted per chapter capturing every statistical test statistic, p-value, RMSE, F1-score, SSIM, PSNR, VIF, and ablation score for cross-referencing in `report.md`.
- **Jupyter Book (`PreprocessingBook`)**: Static web publication built from `_config.yml`, `_toc.yml`, Markdown chapters, and executed Jupyter notebooks.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of required core and `[Nâng cao]` analyses for Part (a) Tabular Data and Part (b) Digital Image Data are implemented, executed, and documented with quantitative tables and visualizations.
- **SC-002**: 100% of notebooks execute cleanly from top to bottom with zero runtime errors, and the Jupyter Book builds cleanly into static HTML.
- **SC-003**: Every numeric metric and statistical test result is both printed in notebook output and stored in a named Python variable, and cross-referenced accurately in `book/report.md`.
- **SC-004**: Repository Git history contains clean, granular, descriptive commits covering every project milestone from Spec Kit setup through final book build, with zero raw datasets or virtual environment files tracked in Git.

## Assumptions

- Public internet access is available during data preparation to download datasets from Hugging Face (no private Kaggle credentials required).
- The project runs on a Windows local workstation with Python 3.11 and CPU execution; therefore, dataset sizes and heavy algorithms (e.g., MICE, LOF, DBSCAN, t-SNE, image ablation) will be configured for clean, deterministic, practical execution times without sacrificing statistical validity or rubric thresholds (>=10,000 tabular rows; >=5,000 images across >=5 classes).
- Final GitHub Pages publishing requires the student to push the repository to their personal GitHub remote and enable GitHub Pages (we will include a ready-to-use GitHub Actions workflow `.github/workflows/deploy-book.yml` and clear instructions in `README.md`).
