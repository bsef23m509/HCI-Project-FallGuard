"""
FallGuard - Inference Module
Loads the trained Logistic Regression pipeline and predicts fall events.
Completely independent of FastAPI; can be tested standalone.
"""

import json
import numpy as np
import joblib
from pathlib import Path
from typing import Union

DEFAULT_MODEL_DIR = Path(__file__).parent.parent / "models"


class FallDetector:
    """Wraps the trained sklearn Pipeline for fall detection inference."""

    def __init__(self, model_dir: Union[str, Path] = DEFAULT_MODEL_DIR):
        model_dir = Path(model_dir)
        pipeline_path = model_dir / "fall_detection_pipeline.joblib"
        meta_path     = model_dir / "metadata.json"

        if not pipeline_path.exists():
            raise FileNotFoundError(
                f"Model not found at {pipeline_path}. "
                "Run fall_detection/src/train.py first."
            )

        self.pipeline = joblib.load(pipeline_path)

        with open(meta_path) as f:
            self.metadata = json.load(f)

        self.class_map    = {int(k): v for k, v in self.metadata["class_map"].items()}
        self.feature_names = self.metadata["feature_names"]
        self.window_size  = self.metadata["window_size_timesteps"]
        self.threshold    = self.metadata.get("decision_threshold", 0.5)

    # ------------------------------------------------------------------ #
    # Import lazily to avoid circular imports during package init          #
    # ------------------------------------------------------------------ #
    @staticmethod
    def _extract(window: np.ndarray) -> np.ndarray:
        import sys
        sys.path.insert(0, str(Path(__file__).parent))
        from feature_extraction import extract_features_single
        return extract_features_single(window).reshape(1, -1)

    # ------------------------------------------------------------------ #

    def predict_window(self, window: np.ndarray) -> dict:
        """
        Predict class for a single 512-timestep window.

        Args:
            window: 1-D array of shape (512,)

        Returns:
            {
                "predicted_class": "non_fall" | "fall",
                "predicted_label": 0 | 1,
                "confidence": float,          # probability of predicted class
                "class_probabilities": {
                    "non_fall": float,
                    "fall": float,
                },
                "above_threshold": bool,
                "note": str,
            }
        """
        window = np.asarray(window, dtype=np.float64)
        if window.ndim != 1 or len(window) != self.window_size:
            raise ValueError(
                f"Expected 1-D array of length {self.window_size}, "
                f"got shape {window.shape}"
            )

        if np.isnan(window).any() or np.isinf(window).any():
            raise ValueError("Window contains NaN or Inf values.")

        features = self._extract(window)
        proba    = self.pipeline.predict_proba(features)[0]
        label    = int(proba[1] >= self.threshold)
        cls_name = self.class_map[label]
        confidence = float(proba[label])

        return {
            "predicted_class":    cls_name,
            "predicted_label":    label,
            "confidence":         confidence,
            "class_probabilities": {
                self.class_map[i]: float(p) for i, p in enumerate(proba)
            },
            "above_threshold": bool(proba[1] >= self.threshold),
            "note": (
                "Probabilities are from an uncalibrated Logistic Regression model "
                "and represent relative likelihood, not calibrated risk."
            ),
        }

    def predict_batch(self, X: np.ndarray) -> list:
        """Predict for a batch of windows; returns list of result dicts."""
        return [self.predict_window(X[i]) for i in range(len(X))]

    def model_info(self) -> dict:
        return {
            "model_name":    self.metadata.get("model_name"),
            "model_type":    self.metadata.get("model_type"),
            "version":       self.metadata.get("model_version"),
            "n_features":    self.metadata.get("n_features"),
            "window_size":   self.window_size,
            "class_map":     self.class_map,
            "feature_names": self.feature_names,
            "threshold":     self.threshold,
            "training_date": self.metadata.get("training_date"),
            "test_metrics":  self.metadata.get("evaluation", {}).get("test", {}),
        }


# Convenience top-level function
def predict_motion(sensor_data: Union[list, np.ndarray],
                   model_dir: Union[str, Path] = DEFAULT_MODEL_DIR) -> dict:
    """
    Predict fall event from raw sensor window data.
    Convenience wrapper; creates a FallDetector instance on each call.
    For repeated inference, create FallDetector once and call predict_window.
    """
    detector = FallDetector(model_dir)
    return detector.predict_window(np.asarray(sensor_data))


if __name__ == "__main__":
    # Smoke-test: load model and run a dummy prediction
    det = FallDetector()
    info = det.model_info()
    print("Model loaded:", info["model_name"], "v" + info["version"])
    print("Features:", info["n_features"])

    rng  = np.random.default_rng(0)
    win  = rng.normal(-0.03, 0.10, 512).astype(np.float64)
    pred = det.predict_window(win)
    print("Prediction:", pred["predicted_class"], f"(conf={pred['confidence']:.3f})")
