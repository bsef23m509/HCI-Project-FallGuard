"""
FallGuard - Legacy Demo Data Loader

Pairs 512-value input segments with individual label bytes for demo replay.
The source has three-byte one-hot rows and 1,536 input values per record.
Flattening the labels makes two zero targets and one positive target per record,
regardless of the source class. See fall_detection/README.md for details.
"""

import numpy as np
from pathlib import Path

WINDOW_SIZE = 512

CLASS_MAP = {
    0: "non_fall",
    1: "fall",
}

CLASS_NAMES = ["non_fall", "fall"]


def load_dataset(data_dir: str | Path) -> dict:
    """
    Load the legacy demo representation of all three archive splits.

    Args:
        data_dir: Path to the 'Three Classes' directory.

    Returns:
        Input arrays, per-byte targets, source weights and demo class metadata.
    """
    data_dir = Path(data_dir)
    if not data_dir.exists():
        raise FileNotFoundError(f"Data directory not found: {data_dir}")

    def load_X(fname):
        raw = np.frombuffer(open(data_dir / fname, "rb").read(), dtype=np.float32)
        return raw

    def load_y(fname):
        return np.frombuffer(open(data_dir / fname, "rb").read(), dtype=np.uint8)

    y_train = load_y("y_train_3")
    y_val   = load_y("y_val_3")
    y_test  = load_y("y_test_3")

    X_train = load_X("x_train_3").reshape(len(y_train), WINDOW_SIZE)
    X_val   = load_X("x_val_3").reshape(len(y_val),   WINDOW_SIZE)
    X_test  = load_X("x_test_3").reshape(len(y_test), WINDOW_SIZE)

    # Retain the source weights for inspection. The demo fit uses balanced weights.
    raw_weights = np.loadtxt(data_dir / "weights_3.txt")

    return {
        "X_train": X_train,
        "X_val":   X_val,
        "X_test":  X_test,
        "y_train": y_train,
        "y_val":   y_val,
        "y_test":  y_test,
        "raw_class_weights": raw_weights,
        "window_size": WINDOW_SIZE,
        "class_map": CLASS_MAP,
        "class_names": CLASS_NAMES,
        "n_classes": 2,
    }


def summarise(data: dict) -> None:
    """Print a concise dataset summary."""
    for split in ("train", "val", "test"):
        X = data[f"X_{split}"]
        y = data[f"y_{split}"]
        vals, cnts = np.unique(y, return_counts=True)
        dist = {CLASS_MAP.get(int(v), str(v)): int(c) for v, c in zip(vals, cnts)}
        print(f"  {split:5s}: {X.shape}  labels={dist}")
