"""
FallGuard - Inference Service (FastAPI singleton wrapper)
Loads the FallDetector once at application startup.
"""

import numpy as np
from pathlib import Path
from functools import lru_cache

MODEL_DIR = Path(__file__).parents[2] / "fall_detection" / "models"


@lru_cache(maxsize=1)
def get_detector():
    """Return a cached FallDetector instance (loaded once at startup)."""
    import sys
    sys.path.insert(0, str(Path(__file__).parents[2] / "fall_detection" / "src"))
    from inference import FallDetector
    return FallDetector(MODEL_DIR)


def run_prediction(sensor_window: list) -> dict:
    """
    Run fall detection on a raw sensor window.

    Args:
        sensor_window: list of 512 float values

    Returns:
        Prediction result dict from FallDetector.predict_window
    """
    detector = get_detector()
    window   = np.asarray(sensor_window, dtype=np.float64)
    return detector.predict_window(window)


def get_model_info() -> dict:
    return get_detector().model_info()
