<!--
Sync Impact Report
- Version change: template -> 1.0.0 (initial ratification)
- Modified principles: initial creation (I through VI)
- Added sections: Technical Stack & Environment Constraints, Git & Workflow Discipline
- Removed sections: none
- Follow-up TODOs: none
-->

# Data Preprocessing Project Constitution

## Core Principles

### I. Statistical Rigor & Quantitative Justification (NON-NEGOTIABLE)
Every preprocessing decision MUST be backed by statistical testing or quantitative metrics rather than intuition. Normality tests, correlation analysis, Little's MCAR test, imputation RMSE, outlier Jaccard overlap, KS tests, Levene's test, VIF, cross-validation F1-score, SSIM/PSNR, PCA explained variance, ANOVA, and ablation studies MUST be computed on real data, printed clearly, and stored in named Python variables for automated or manual audit.

### II. Structured Pedagogical Notebook Format
Every preprocessing technique in every Jupyter notebook MUST follow a strict three-cell cadence:
1. A Markdown cell explaining the underlying theory, rationale, and mathematical formulas (LaTeX).
2. A clean, reproducible, well-commented Python code cell executing the technique and storing all numeric outputs in Python variables.
3. A Markdown cell analyzing the quantitative results, comparing alternatives, and drawing critical conclusions.
All user-facing notebook prose, chart annotations/captions, `index.md`, `report.md`, and `README.md` content MUST be written in clear, academic Vietnamese, while Spec Kit governance and specification documents under `.specify/` and `specs/` remain in English.

### III. Zero-Leakage Reproducibility
All stochastic operations (train/test splits, cross-validation, artificial missingness injection, sampling, isolation forests, t-SNE, augmentation, classifiers) MUST use a fixed random seed (`RANDOM_STATE = 42`). Any supervised transformation—including scaling, imputation, target encoding, PCA, and class-imbalance resampling (SMOTE/ADASYN/Random Undersampling)—MUST be fit strictly on training folds/splits and evaluated on untouched validation/test data to prevent data leakage.

### IV. Clean End-to-End Execution & Single-Book Delivery
The sole deliverable is a single **Jupyter Book** built from the repository and publishable to **GitHub Pages**. Every notebook chapter MUST execute cleanly from top to bottom with zero runtime errors and zero manual intervention before build. Large raw datasets MUST NOT be committed to Git; instead, notebooks or helper modules MUST reproducibly download and prepare public datasets hosted on Kaggle or Hugging Face, with full source links documented in `README.md`.

### V. Full Rubric & Advanced Bonus Coverage
The project covers **Part (a): Tabular Data** and **Part (b): Digital Image Data**, including all **`[Nâng cao]` (Advanced)** bonus sections (class imbalance resampling for Tabular; full-dataset PCA + Sobel/Prewitt/Canny edge detection with ANOVA for Images) plus dedicated comparative report chapters (`report.md`) targeting the 90–100% Excellent rubric band.

### VI. Spec-Driven Development & Granular Git Commit History (NON-NEGOTIABLE)
All implementation MUST strictly follow the 6-gate GitHub Spec Kit lifecycle (`constitution` → `specify` → `clarify` → `plan` → `tasks` → `implement`). Because the grading rubric evaluates workflow transparency via Git history, every logical milestone—Spec Kit artifacts, environment setup, data loaders, individual EDA/preprocessing sections, ablation studies, report chapters, and Jupyter Book configuration—MUST be committed as clean, atomic, descriptive Git commits.

## Technical Stack & Environment Constraints

- **Language & Runtime**: Python 3.11 managed in an isolated project virtual environment (`.venv`, excluded from Git) with exact pinned versions exported to `requirements.txt`.
- **Allowed Libraries**: `numpy`, `pandas`, `matplotlib`, `seaborn`, `scikit-learn`, `scipy`, `statsmodels`, `opencv-python` / `Pillow`, `missingno`, `imbalanced-learn`, `category_encoders`, `imagehash`, `umap-learn`, Hugging Face `datasets` / Kaggle downloaders, `jupyter-book`, and `ghp-import` (or GitHub Actions workflow for GitHub Pages).
- **Repository Structure**:
  - `README.md` (Student: Nguyễn Tiến Cường, MSSV: 24127337; dataset links; setup & build instructions)
  - `requirements.txt`
  - `book/` (`_config.yml`, `_toc.yml`, `index.md`, `01_EDA_tabular.ipynb`, `02_preprocessing_tabular.ipynb`, `04_EDA_image.ipynb`, `05_preprocessing_image.ipynb`, `report.md`)
  - `src/` (reusable helper utilities for data loading, statistical tests, and pipelines)
  - `data/raw/` and `data/processed/` (gitignored; populated reproducibly by code)

## Development Workflow & Quality Gates

- **Gate Enforcement**: No source code, helper module, or Jupyter notebook may be created or edited until `.specify/memory/constitution.md`, `specs/<NNN-feature>/spec.md`, `plan.md`, and `tasks.md` are complete and all `[NEEDS CLARIFICATION]` items are resolved.
- **Verification Before Commit**: Every notebook or script edit MUST be executed and verified (zero exceptions, expected shapes/metrics printed, figures rendered) before committing and checking off the corresponding task in `tasks.md`.
- **Book Build Gate**: `jupyter-book build book/` MUST succeed with zero execution errors prior to final submission and GitHub Pages deployment.

## Governance

This constitution supersedes ad-hoc practices for this repository. Amendments require explicit rationale, a semantic version bump (`MAJOR` for principle removals/redefinitions, `MINOR` for new principles or expanded scope, `PATCH` for wording clarifications), and updating `Last Amended`. Every implementation task and commit MUST comply with Principles I–VI.

**Version**: 1.0.0 | **Ratified**: 2026-12-05 | **Last Amended**: 2026-12-05
