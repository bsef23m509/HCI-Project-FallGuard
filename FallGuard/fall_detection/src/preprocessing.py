"""
FallGuard - Preprocessing Module
Prepares the legacy demo segments for Logistic Regression feature extraction.
See fall_detection/README.md for the source-record and label alignment.
"""

import numpy as np
from pathlib import Path
from typing import Tuple

from data_loader import load_dataset, CLASS_MAP, WINDOW_SIZE


def prepare_splits(data_dir: str | Path) -> dict:
    """
    Load the legacy segments and convert arrays to the demo feature dtypes.
    """
    data = load_dataset(data_dir)

    X_train = data["X_train"].astype(np.float64)
    X_val   = data["X_val"].astype(np.float64)
    X_test  = data["X_test"].astype(np.float64)
    y_train = data["y_train"].astype(np.int32)
    y_val   = data["y_val"].astype(np.int32)
    y_test  = data["y_test"].astype(np.int32)

    return {
        "X_train": X_train,
        "X_val":   X_val,
        "X_test":  X_test,
        "y_train": y_train,
        "y_val":   y_val,
        "y_test":  y_test,
        "class_map": data["class_map"],
        "window_size": WINDOW_SIZE,
        "n_classes": data["n_classes"],
    }


def merge_train_val(splits: dict) -> Tuple[np.ndarray, np.ndarray]:
    """
    Combine the archive train and validation inputs for the demo fit.
    This helper excludes the archive test inputs.
    """
    X = np.vstack([splits["X_train"], splits["X_val"]])
    y = np.concatenate([splits["y_train"], splits["y_val"]])
    return X, y


def print_split_summary(splits: dict) -> None:
    cmap = splits["class_map"]
    for name in ("train", "val", "test"):
        X = splits[f"X_{name}"]
        y = splits[f"y_{name}"]
        vals, cnts = np.unique(y, return_counts=True)
        dist = {cmap[int(v)]: int(c) for v, c in zip(vals, cnts)}
        print(f"  {name:5s}: {X.shape}  labels={dist}")
