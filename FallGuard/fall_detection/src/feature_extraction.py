"""
FallGuard - Feature Extraction
Extracts statistical and motion-based features from 512-timestep signal windows.
Only features supported by the available 1D signal are included.
"""

import numpy as np
from typing import List


FEATURE_NAMES: List[str] = [
    "mean",
    "std",
    "min",
    "max",
    "median",
    "variance",
    "range",
    "rms",
    "energy",
    "signal_magnitude_area",
    "skewness",
    "kurtosis",
    "zero_crossing_rate",
    "mean_absolute_deviation",
    "interquartile_range",
    "peak_count_normalized",
]

N_FEATURES = len(FEATURE_NAMES)


def extract_features_single(window: np.ndarray) -> np.ndarray:
    """
    Extract statistical features from a single 512-timestep window.

    Args:
        window: 1-D array of shape (512,)

    Returns:
        feature vector of shape (N_FEATURES,)
    """
    w = window.astype(np.float64)
    n = len(w)

    mean = np.mean(w)
    std  = np.std(w)
    mn   = np.min(w)
    mx   = np.max(w)
    med  = np.median(w)
    var  = np.var(w)
    rng  = mx - mn
    rms  = np.sqrt(np.mean(w ** 2))
    energy = np.sum(w ** 2)
    sma  = np.sum(np.abs(w)) / n

    # Skewness (third standardised moment)
    if std > 0:
        skew = np.mean(((w - mean) / std) ** 3)
        kurt = np.mean(((w - mean) / std) ** 4) - 3.0
    else:
        skew = 0.0
        kurt = 0.0

    # Zero-crossing rate
    zcr = np.sum(np.diff(np.sign(w)) != 0) / (n - 1)

    # Mean absolute deviation
    mad = np.mean(np.abs(w - mean))

    # Interquartile range
    iqr = np.percentile(w, 75) - np.percentile(w, 25)

    # Normalised peak count (number of local maxima per timestep)
    peaks = np.sum((w[1:-1] > w[:-2]) & (w[1:-1] > w[2:])) / n

    return np.array([
        mean, std, mn, mx, med, var, rng, rms, energy,
        sma, skew, kurt, zcr, mad, iqr, peaks,
    ], dtype=np.float64)


def extract_features_batch(X: np.ndarray) -> np.ndarray:
    """
    Extract features from a batch of windows.

    Args:
        X: array of shape (n_windows, 512)

    Returns:
        feature matrix of shape (n_windows, N_FEATURES)
    """
    if X.ndim == 1:
        return extract_features_single(X).reshape(1, -1)
    return np.vstack([extract_features_single(X[i]) for i in range(len(X))])


def get_feature_names() -> List[str]:
    return list(FEATURE_NAMES)
