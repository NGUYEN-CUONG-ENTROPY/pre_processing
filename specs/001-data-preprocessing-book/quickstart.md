# Quickstart & Validation Guide: Data Preprocessing Jupyter Book

**Feature**: `001-data-preprocessing-book` | **Date**: 2026-12-05

## 1. Environment Setup (Windows PowerShell)

```powershell
# Create Python 3.11 virtual environment using uv
uv venv --python 3.11 .venv
.\.venv\Scripts\Activate.ps1

# Install pinned dependencies
uv pip install -r requirements.txt
```

## 2. Reproducible End-to-End Verification

```powershell
# 1. Verify data loaders (populates gitignored data/raw/)
python -c "from src.data_loader import load_adult_census, load_plantvillage_subset; df = load_adult_census(); print('Tabular:', df.shape); img_df = load_plantvillage_subset(); print('Image:', img_df.shape, img_df['label_name'].nunique())"

# 2. Execute all 4 Jupyter notebooks cleanly from top to bottom
jupyter nbconvert --to notebook --execute --inplace book/01_EDA_tabular.ipynb
jupyter nbconvert --to notebook --execute --inplace book/02_preprocessing_tabular.ipynb
jupyter nbconvert --to notebook --execute --inplace book/04_EDA_image.ipynb
jupyter nbconvert --to notebook --execute --inplace book/05_preprocessing_image.ipynb

# 3. Build Jupyter Book into static HTML
jupyter-book build book/
```

## 3. Expected Outcomes

- `data/raw/adult_census.csv` has 32,561 rows, 15 columns, and $\ge 5\%$ missingness in `workclass` and `occupation`.
- `data/raw/plantvillage_subset/metadata.csv` has $\ge 5{,}000$ RGB images across $\ge 5$ classes with imbalance ratio $> 3\times$.
- All 4 notebooks execute with exit code 0 and zero tracebacks.
- `book/_build/html/index.html` renders all chapters (`index.md`, `01`–`05`, `report.md`) with all tables, LaTeX formulas, and figures visible.
- `git status` shows zero tracked files under `.venv/`, `data/raw/`, `data/processed/`, or `book/_build/`.
