"""
FallGuard - Logistic Regression Training Pipeline
Trains a binary fall-detection classifier on extracted statistical features.

Configuration:
  Solver:        lbfgs (supports L2 regularisation, good for dense data)
  Regularisation: L2, C=1.0 (default; conservative, no test-based tuning)
  Max iterations: 2000 (sufficient convergence for ~300K samples, 16 features)
  Class weight:  balanced (compensates for 2:1 non_fall:fall imbalance)
  Scaling:       StandardScaler (required for distance-based solvers)
  Random seed:   42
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
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    roc_auc_score,
    accuracy_score,
    precision_recall_fscore_support,
)

# Allow running from either src/ or project root
sys.path.insert(0, str(Path(__file__).parent))

from preprocessing import prepare_splits, merge_train_val, print_split_summary
from feature_extraction import extract_features_batch, get_feature_names, N_FEATURES

DATA_DIR   = Path(__file__).parents[3] / "SisFall-Enhanced" / "Three Classes"
MODEL_DIR  = Path(__file__).parent.parent / "models"
RESULTS_DIR = Path(__file__).parent.parent / "results"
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


def evaluate(pipeline: Pipeline, X_feat: np.ndarray, y: np.ndarray,
             split_name: str, class_names: list) -> dict:
    y_pred = pipeline.predict(X_feat)
    y_prob = pipeline.predict_proba(X_feat)[:, 1]

    acc  = accuracy_score(y, y_pred)
    auc  = roc_auc_score(y, y_prob)
    prec, rec, f1, _ = precision_recall_fscore_support(
        y, y_pred, average="macro", zero_division=0
    )
    report = classification_report(y, y_pred, target_names=class_names, digits=4)
    cm = confusion_matrix(y, y_pred)

    per_class_p, per_class_r, per_class_f, per_class_sup = precision_recall_fscore_support(
        y, y_pred, zero_division=0
    )

    print(f"\n{'='*55}")
    print(f"Evaluation — {split_name}")
    print(f"{'='*55}")
    print(f"  Accuracy:       {acc:.4f}")
    print(f"  ROC-AUC:        {auc:.4f}")
    print(f"  Macro Precision:{prec:.4f}")
    print(f"  Macro Recall:   {rec:.4f}")
    print(f"  Macro F1:       {f1:.4f}")
    print(f"\nClassification Report:\n{report}")
    print(f"Confusion Matrix:\n{cm}")

    return {
        "split": split_name,
        "accuracy": float(acc),
        "roc_auc": float(auc),
        "macro_precision": float(prec),
        "macro_recall": float(rec),
        "macro_f1": float(f1),
        "per_class": {
            class_names[i]: {
                "precision": float(per_class_p[i]),
                "recall":    float(per_class_r[i]),
                "f1":        float(per_class_f[i]),
                "support":   int(per_class_sup[i]),
            }
            for i in range(len(class_names))
        },
        "confusion_matrix": cm.tolist(),
    }


def save_model_and_metadata(pipeline: Pipeline, eval_metrics: dict,
                            class_map: dict, feature_names: list,
                            window_size: int) -> None:
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    model_path = MODEL_DIR / "fall_detection_pipeline.joblib"
    joblib.dump(pipeline, model_path)
    print(f"\n  Model saved: {model_path}")

    metadata = {
        "model_name": "FallGuard Fall Detection",
        "model_type": "LogisticRegression",
        "dataset_source": "SisFall Enhanced (Three Classes - Preprocessed Binary)",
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
        "split_methodology": "Pre-split by dataset provider; no participant IDs in binary files",
        "training_date": datetime.now().isoformat(),
        "model_version": "1.0.0",
        "decision_threshold": 0.5,
        "threshold_note": (
            "Default threshold 0.5. In a safety-critical application, "
            "lower thresholds increase recall at the cost of more false positives."
        ),
        "evaluation": eval_metrics,
    }

    meta_path = MODEL_DIR / "metadata.json"
    with open(meta_path, "w") as f:
        json.dump(metadata, f, indent=2)
    print(f"  Metadata saved: {meta_path}")

    results_path = RESULTS_DIR / "evaluation_metrics.json"
    with open(results_path, "w") as f:
        json.dump(eval_metrics, f, indent=2)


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
    X_test_feat  = extract_features_batch(splits["X_test"])
    print(f"  Feature extraction time: {time.time()-t0:.1f}s")
    print(f"  Feature matrix shape (train): {X_train_feat.shape}")
    print(f"  Features: {get_feature_names()}")

    # For final model: train on train+val, evaluate on test
    X_all_feat = np.vstack([X_train_feat, X_val_feat])
    y_all      = np.concatenate([splits["y_train"], splits["y_val"]])

    print("\n[3] Building Logistic Regression pipeline...")
    pipeline = build_pipeline()

    print("\n[4] Training...")
    t0 = time.time()
    pipeline.fit(X_all_feat, y_all)
    print(f"  Training time: {time.time()-t0:.1f}s")

    class_names = [splits["class_map"][k] for k in sorted(splits["class_map"])]

    print("\n[5] Evaluating on held-out test set...")
    test_metrics = evaluate(pipeline, X_test_feat, splits["y_test"],
                            "Test", class_names)

    # Also evaluate on val for reference
    val_metrics  = evaluate(pipeline, X_val_feat, splits["y_val"],
                            "Validation", class_names)

    print("\n[6] Saving model and metadata...")
    save_model_and_metadata(
        pipeline,
        {"test": test_metrics, "val": val_metrics},
        splits["class_map"],
        get_feature_names(),
        splits["window_size"],
    )

    print("\n" + "=" * 55)
    print("TRAINING COMPLETE")
    print(f"  Test Accuracy: {test_metrics['accuracy']:.4f}")
    print(f"  Test ROC-AUC:  {test_metrics['roc_auc']:.4f}")
    print(f"  Fall Recall:   {test_metrics['per_class']['fall']['recall']:.4f}")
    print("=" * 55)


if __name__ == "__main__":
    main()
