"""
FallGuard - Data Loader
Loads the SisFall Enhanced pre-segmented binary dataset.

Dataset discovery: The dataset is binary numpy arrays (float32 for X, uint8 for y).
Each sample is a 512-timestep 1D signal window. Only 2 classes exist: 0=non_fall, 1=fall.
No participant IDs are available from these binary files.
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
    Load all splits from the SisFall Enhanced binary files.

    Args:
        data_dir: Path to the 'Three Classes' directory.

    Returns:
        dict with keys X_train, X_val, X_test, y_train, y_val, y_test, class_weights.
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

    # weights_3.txt has 3 entries but only 2 classes exist in the data.
    # We use inverse-frequency weighting during training instead.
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
