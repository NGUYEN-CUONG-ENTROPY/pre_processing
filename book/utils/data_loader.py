"""Reproducible Hugging Face dataset loaders with local caching under data/raw/."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RAW_DIR = PROJECT_ROOT / "data" / "raw"
DEFAULT_PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def load_adult_census(raw_dir: Optional[Path | str] = None) -> pd.DataFrame:
    """Download (if needed) and load the Adult Census Income dataset from Hugging Face.

    Source: https://huggingface.co/datasets/scikit-learn/adult-census-income
    - Normalizes whitespace in string columns and converts '?' sentinels to NaN.
    - Caches cleanly to data/raw/adult_census.csv (gitignored).
    """
    raw_path = Path(raw_dir) if raw_dir is not None else DEFAULT_RAW_DIR
    raw_path.mkdir(parents=True, exist_ok=True)
    csv_path = raw_path / "adult_census.csv"

    if csv_path.exists():
        df = pd.read_csv(csv_path, keep_default_na=True)
    else:
        from datasets import load_dataset

        ds = load_dataset("scikit-learn/adult-census-income", split="train")
        df = ds.to_pandas()
        for col in df.select_dtypes(include=["object", "string"]).columns:
            df[col] = df[col].astype(str).str.strip()
            df.loc[df[col].isin(["?", "", "nan", "None"]), col] = np.nan
        df.to_csv(csv_path, index=False)

    return df


# Curated 6-class subset from PlantVillage (256x256 RGB) with realistic >3.5x class imbalance
# Total target: 6,250 images across 6 distinct leaf classes (exceeds >=5 classes, >=5,000 images)
DEFAULT_PLANTVILLAGE_QUOTAS = {
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": 1800,
    "Tomato___Bacterial_spot": 1400,
    "Tomato___Late_blight": 1100,
    "Tomato___healthy": 900,
    "Potato___Early_blight": 650,
    "Apple___Apple_scab": 400,
}


def load_plantvillage_subset(
    raw_dir: Optional[Path | str] = None,
    class_quotas: Optional[dict[str, int]] = None,
    seed: int = 42,
) -> pd.DataFrame:
    """Stream and cache a deterministic RGB subset of PlantVillage from Hugging Face.

    Source: https://huggingface.co/datasets/BrandonFors/Plant-Diseases-PlantVillage-Dataset
    - Saves RGB images under data/raw/plantvillage_subset/<class_name>/ (gitignored).
    - Persists metadata.csv with image_id, filepath, label_idx, label_name, width, height.
    """
    raw_path = Path(raw_dir) if raw_dir is not None else DEFAULT_RAW_DIR
    subset_dir = raw_path / "plantvillage_subset"
    meta_path = subset_dir / "metadata.csv"

    if meta_path.exists():
        meta_df = pd.read_csv(meta_path)
        # Ensure filepaths resolve cleanly relative to PROJECT_ROOT
        meta_df["abs_path"] = meta_df["rel_path"].apply(lambda p: str(PROJECT_ROOT / p))
        return meta_df

    from datasets import load_dataset

    quotas = class_quotas or DEFAULT_PLANTVILLAGE_QUOTAS
    subset_dir.mkdir(parents=True, exist_ok=True)

    ds = load_dataset(
        "BrandonFors/Plant-Diseases-PlantVillage-Dataset",
        split="train",
        streaming=True,
    )
    label_names = ds.features["label"].names

    # Map requested class names to dataset integer label IDs; fallback cleanly if naming differs
    name_to_id = {name: idx for idx, name in enumerate(label_names)}
    selected_targets: dict[int, tuple[str, int]] = {}
    for cname, cap in quotas.items():
        if cname in name_to_id:
            selected_targets[name_to_id[cname]] = (cname, cap)

    if len(selected_targets) < 5:
        # Deterministic fallback to first 6 classes with staggered quotas (>3.5x imbalance)
        fallback_caps = [1800, 1400, 1100, 900, 650, 400]
        selected_targets = {
            idx: (label_names[idx], fallback_caps[idx]) for idx in range(6)
        }

    counts = {lid: 0 for lid in selected_targets}
    records = []
    # Shuffle stream buffer deterministically for representative sampling
    ds_shuffled = ds.shuffle(seed=seed, buffer_size=2000)

    for sample in ds_shuffled:
        lid = int(sample["label"])
        if lid not in selected_targets:
            continue
        cname, cap = selected_targets[lid]
        if counts[lid] >= cap:
            continue

        img = sample["image"].convert("RGB")
        class_dir = subset_dir / cname
        class_dir.mkdir(parents=True, exist_ok=True)

        idx_in_class = counts[lid]
        img_id = f"{cname}_{idx_in_class:04d}"
        img_path = class_dir / f"{img_id}.jpg"
        img.save(img_path, format="JPEG", quality=95)

        rel_path = img_path.relative_to(PROJECT_ROOT).as_posix()
        records.append(
            {
                "image_id": img_id,
                "rel_path": rel_path,
                "label_idx": lid,
                "label_name": cname,
                "width": img.width,
                "height": img.height,
            }
        )
        counts[lid] += 1

        if all(counts[k] >= selected_targets[k][1] for k in selected_targets):
            break

    meta_df = pd.DataFrame(records)
    # Remap label_idx to compact 0..K-1 sorted by class name
    sorted_classes = sorted(meta_df["label_name"].unique())
    compact_map = {c: i for i, c in enumerate(sorted_classes)}
    meta_df["label_idx"] = meta_df["label_name"].map(compact_map)
    meta_df.to_csv(meta_path, index=False)
    meta_df["abs_path"] = meta_df["rel_path"].apply(lambda p: str(PROJECT_ROOT / p))
    return meta_df
