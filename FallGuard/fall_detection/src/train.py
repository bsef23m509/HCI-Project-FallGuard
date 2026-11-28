"""
FallGuard - Logistic Regression Training Pipeline
Builds the legacy Logistic Regression artifact used to drive demo events.

Configuration:
  Solver:        lbfgs (supports L2 regularisation, good for dense data)
  Regularisation: L2, C=1.0 (default; conservative, no test-based tuning)
  Max iterations: 2000 (sufficient convergence for ~300K samples, 16 features)
  Class weight:  balanced over legacy byte-level targets
  Scaling:       StandardScaler (required for distance-based solvers)
  Random seed:   42

The 2:1 target ratio follows from one-hot rows being flattened into bytes.
See fall_detection/README.md for the verified archive layout and implications.
"""

import sys
import json
import time
import numpy as np
import joblib
from datetime import datetime
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
# Allow running from either src/ or project root
sys.path.insert(0, str(Path(__file__).parent))

from preprocessing import prepare_splits, merge_train_val, print_split_summary
from feature_extraction import extract_features_batch, get_feature_names, N_FEATURES

DATA_DIR   = Path(__file__).parents[3] / "SisFall-Enhanced" / "Three Classes"
MODEL_DIR  = Path(__file__).parent.parent / "models"
RANDOM_SEED = 42


def build_pipeline() -> Pipeline:
    return Pipeline([
        ("scaler", StandardScaler()),
        ("lr", LogisticRegression(
            solver="lbfgs",
            C=1.0,
            max_iter=2000,
            class_weight="balanced",
            random_state=RANDOM_SEED,
            n_jobs=-1,
            verbose=1,
        )),
    ])


def save_model_and_metadata(pipeline: Pipeline,
                            class_map: dict, feature_names: list,
                            window_size: int) -> None:
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    model_path = MODEL_DIR / "fall_detection_pipeline.joblib"
    joblib.dump(pipeline, model_path)
    print(f"\n  Model saved: {model_path}")

    metadata = {
        "model_name": "FallGuard Fall Detection",
        "model_type": "LogisticRegression",
        "dataset_source": "SisFall Enhanced (local demo adapter)",
        "dataset_version": "Three Classes",
        "class_labels": list(class_map.keys()),
        "class_map": {str(k): v for k, v in class_map.items()},
        "feature_names": feature_names,
        "n_features": len(feature_names),
        "window_size_timesteps": window_size,
        "window_overlap": "unknown (pre-segmented dataset)",
        "sampling_rate": "unknown (not available in binary dataset)",
        "scaling": "StandardScaler (zero mean, unit variance)",
        "solver": "lbfgs",
        "regularisation": "L2 (C=1.0)",
        "max_iter": 2000,
        "class_weight": "balanced",
        "random_seed": RANDOM_SEED,
        "split_methodology": "Legacy parsing of the provider files, retained for demo reproduction.",
        "training_date": datetime.now().isoformat(),
        "model_version": "1.0.0",
        "decision_threshold": 0.5,
        "threshold_note": (
            "Default threshold 0.5. In a safety-critical application, "
            "lower thresholds increase recall at the cost of more false positives."
        ),
        "validation_status": "unvalidated_demo",
    }

    meta_path = MODEL_DIR / "metadata.json"
    with open(meta_path, "w") as f:
        json.dump(metadata, f, indent=2)
    print(f"  Metadata saved: {meta_path}")

def main():
    print("=" * 55)
    print("FallGuard — Logistic Regression Training")
    print("=" * 55)

    print("\n[1] Loading and preprocessing data...")
    splits = prepare_splits(DATA_DIR)
    print_split_summary(splits)

    print("\n[2] Extracting features...")
    t0 = time.time()
    X_train_feat = extract_features_batch(splits["X_train"])
    X_val_feat   = extract_features_batch(splits["X_val"])
    print(f"  Feature extraction time: {time.time()-t0:.1f}s")
    print(f"  Feature matrix shape (train): {X_train_feat.shape}")
    print(f"  Features: {get_feature_names()}")

    # Preserve the demo artifact fit on the legacy train and validation inputs.
    X_all_feat = np.vstack([X_train_feat, X_val_feat])
    y_all      = np.concatenate([splits["y_train"], splits["y_val"]])

    print("\n[3] Building Logistic Regression pipeline...")
    pipeline = build_pipeline()

    print("\n[4] Training...")
    t0 = time.time()
    pipeline.fit(X_all_feat, y_all)
    print(f"  Training time: {time.time()-t0:.1f}s")

    print("\n[5] Saving the demo model and metadata...")
    save_model_and_metadata(
        pipeline,
        splits["class_map"],
        get_feature_names(),
        splits["window_size"],
    )

    print("\n" + "=" * 55)
    print("TRAINING COMPLETE")
    print("=" * 55)


if __name__ == "__main__":
    main()
