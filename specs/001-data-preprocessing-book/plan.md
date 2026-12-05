# Implementation Plan: Data Preprocessing Jupyter Book (Tabular & Digital Image)

**Branch**: `001-data-preprocessing-book` | **Date**: 2026-12-05 | **Spec**: [spec.md](spec.md)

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
