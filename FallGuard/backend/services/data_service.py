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
