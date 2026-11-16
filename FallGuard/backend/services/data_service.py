"""
FallGuard - Data Service
Caches the test-set data so /simulate doesn't reload 720 MB on every call.
Only x_test_3 and y_test_3 are needed at runtime; train/val are not loaded.
"""

import sys
import numpy as np
from pathlib import Path
from functools import lru_cache

DATA_DIR = Path(__file__).parents[3] / "SisFall-Enhanced" / "Three Classes"
WINDOW_SIZE = 512
CLASS_MAP = {0: "non_fall", 1: "fall"}


@lru_cache(maxsize=1)
def get_test_data() -> dict:
    """Load and cache test split (116 MB, loaded once at first request)."""
    sys.path.insert(0, str(Path(__file__).parents[2] / "fall_detection" / "src"))

    y_test = np.frombuffer(open(DATA_DIR / "y_test_3", "rb").read(), dtype=np.uint8)
    X_test = np.frombuffer(open(DATA_DIR / "x_test_3", "rb").read(), dtype=np.float32)
    X_test = X_test.reshape(len(y_test), WINDOW_SIZE)

    return {
        "X_test": X_test,
        "y_test": y_test,
        "n_windows": len(y_test),
        "class_map": CLASS_MAP,
    }


def get_demo_window_indices(n_non_fall: int = 12, n_fall: int = 18) -> list[int]:
    """
    Return a small curated set of window indices for the demo.
    Picks the first n_non_fall non-fall windows and first n_fall fall windows
    from the test set, then interleaves them so the demo feels realistic.
    Total: n_non_fall + n_fall windows.
    """
    data = get_test_data()
    y = data["y_test"]

    nf_indices = np.where(y == 0)[0][:n_non_fall].tolist()
    f_indices  = np.where(y == 1)[0][:n_fall].tolist()

    # Interleave: 2 non-falls, 1 fall, repeat — demo feels like real monitoring
    sequence = []
    nf_pool = list(nf_indices)
    f_pool  = list(f_indices)
    while nf_pool or f_pool:
        if nf_pool:
            sequence.append(nf_pool.pop(0))
        if nf_pool:
            sequence.append(nf_pool.pop(0))
        if f_pool:
            sequence.append(f_pool.pop(0))

    return sequence
