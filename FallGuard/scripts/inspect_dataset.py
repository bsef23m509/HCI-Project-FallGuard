"""
FallGuard - Dataset Inspection Script
Inspects the SisFall Enhanced (Three Classes) preprocessed binary dataset.
"""

import sys
import os
import numpy as np
import json
from pathlib import Path

BASE_PATH = Path(r"E:\University\HCI\project\SisFall-Enhanced\Three Classes")
OUTPUT_PATH = Path(r"E:\University\HCI\project\FallGuard\docs")
RESULTS_PATH = Path(r"E:\University\HCI\project\FallGuard\fall_detection\results")
RESULTS_PATH.mkdir(parents=True, exist_ok=True)

def load_dataset():
    print("=" * 60)
    print("FallGuard — SisFall Enhanced Dataset Inspection")
    print("=" * 60)

    # Load labels
    y_train = np.frombuffer(open(BASE_PATH / 'y_train_3', 'rb').read(), dtype=np.uint8)
    y_val   = np.frombuffer(open(BASE_PATH / 'y_val_3',   'rb').read(), dtype=np.uint8)
    y_test  = np.frombuffer(open(BASE_PATH / 'y_test_3',  'rb').read(), dtype=np.uint8)

    # Load features
    X_train = np.frombuffer(open(BASE_PATH / 'x_train_3', 'rb').read(), dtype=np.float32)
    X_val   = np.frombuffer(open(BASE_PATH / 'x_val_3',   'rb').read(), dtype=np.float32)
    X_test  = np.frombuffer(open(BASE_PATH / 'x_test_3',  'rb').read(), dtype=np.float32)

    WINDOW_SIZE = 512
    X_train = X_train.reshape(y_train.shape[0], WINDOW_SIZE)
    X_val   = X_val.reshape(y_val.shape[0],     WINDOW_SIZE)
    X_test  = X_test.reshape(y_test.shape[0],   WINDOW_SIZE)

    # Load class weights
    class_weights = np.loadtxt(BASE_PATH / 'weights_3.txt')

    return X_train, X_val, X_test, y_train, y_val, y_test, class_weights


def inspect(X_train, X_val, X_test, y_train, y_val, y_test, class_weights):
    print("\n--- File Sizes ---")
    for fname in ['x_train_3','x_val_3','x_test_3','y_train_3','y_val_3','y_test_3','weights_3.txt']:
        p = BASE_PATH / fname
        print(f"  {fname}: {p.stat().st_size:,} bytes")

    print("\n--- Array Shapes ---")
    print(f"  X_train: {X_train.shape}  |  y_train: {y_train.shape}")
    print(f"  X_val:   {X_val.shape}   |  y_val:   {y_val.shape}")
    print(f"  X_test:  {X_test.shape}  |  y_test:  {y_test.shape}")

    total = y_train.shape[0] + y_val.shape[0] + y_test.shape[0]
    print(f"\n  Total windows: {total:,}")
    print(f"  Window size:   512 time steps per sample")
    print(f"  Feature space: 512 values per window (1-D signal)")

    print("\n--- Unique Labels ---")
    all_labels = np.concatenate([y_train, y_val, y_test])
    unique_labels = np.unique(all_labels)
    print(f"  Unique values: {unique_labels}")
    print(f"  Number of classes: {len(unique_labels)}")

    print("\n--- Class Distribution ---")
    for split_name, y in [("Train", y_train), ("Val", y_val), ("Test", y_test), ("All", all_labels)]:
        vals, cnts = np.unique(y, return_counts=True)
        total_split = y.shape[0]
        print(f"  {split_name} (n={total_split:,}):")
        for v, c in zip(vals, cnts):
            print(f"    Class {v}: {c:,}  ({c/total_split*100:.1f}%)")

    print("\n--- Class Weights (from weights_3.txt) ---")
    for i, w in enumerate(class_weights):
        print(f"  Class {i}: {w:.6f}")

    print("\n--- Signal Statistics (X_train) ---")
    print(f"  dtype:   {X_train.dtype}")
    print(f"  min:     {X_train.min():.4f}")
    print(f"  max:     {X_train.max():.4f}")
    print(f"  mean:    {X_train.mean():.4f}")
    print(f"  std:     {X_train.std():.4f}")
    print(f"  NaN:     {np.isnan(X_train).sum()}")
    print(f"  Inf:     {np.isinf(X_train).sum()}")

    # Per-class signal stats
    print("\n--- Per-Class Signal Statistics (X_train) ---")
    for cls in np.unique(y_train):
        mask = y_train == cls
        x_cls = X_train[mask]
        print(f"  Class {cls} (n={mask.sum():,}): mean={x_cls.mean():.4f}  std={x_cls.std():.4f}  "
              f"min={x_cls.min():.4f}  max={x_cls.max():.4f}")

    # Sample window stats
    print("\n--- Example Windows (first window per class in X_train) ---")
    for cls in np.unique(y_train):
        idx = np.where(y_train == cls)[0][0]
        w = X_train[idx]
        print(f"  Class {cls}, window #{idx}: mean={w.mean():.4f}  std={w.std():.4f}  "
              f"rms={np.sqrt(np.mean(w**2)):.4f}  range={w.max()-w.min():.4f}")

    return unique_labels, total


def build_report(unique_labels, total_windows, class_weights, y_train, y_val, y_test):
    # Determine class mapping
    n_classes = len(unique_labels)
    if n_classes == 3:
        class_map = {0: "non_fall", 1: "pre_fall", 2: "fall"}
        # But we need to verify which label is which based on weights
        # Higher weight = fewer samples = rarer = more severe class
        sorted_weights = sorted(enumerate(class_weights), key=lambda x: x[1], reverse=True)
        print("\n--- Inferred Class Mapping (by weight magnitude) ---")
        for rank, (cls_idx, w) in enumerate(sorted_weights):
            print(f"  Class {cls_idx} weight={w:.4f}  -> {'fall' if rank==0 else 'pre_fall' if rank==1 else 'non_fall'}")
    elif n_classes == 2:
        class_map = {0: "non_fall", 1: "fall"}
        print("\n--- Binary Classification (2 classes found) ---")
    else:
        class_map = {i: f"class_{i}" for i in unique_labels}

    return class_map


def save_report(unique_labels, total_windows, class_weights, class_map,
                X_train, y_train, y_val, y_test):
    all_labels = np.concatenate([y_train, y_val, y_test])
    vals, cnts = np.unique(all_labels, return_counts=True)
    class_dist = {int(v): int(c) for v, c in zip(vals, cnts)}

    report = {
        "dataset_name": "SisFall Enhanced (Three Classes - Preprocessed Binary)",
        "dataset_path": str(BASE_PATH),
        "format": "Pre-segmented binary numpy arrays (float32 for X, uint8 for y)",
        "window_size_timesteps": 512,
        "feature_representation": "Single 1D signal per window (512 float32 values)",
        "num_classes": int(len(unique_labels)),
        "class_labels": [int(x) for x in unique_labels],
        "class_map": {str(k): v for k, v in class_map.items()},
        "class_weights": {str(i): float(w) for i, w in enumerate(class_weights)},
        "total_windows": int(total_windows),
        "split_counts": {
            "train": int(y_train.shape[0]),
            "val": int(y_val.shape[0]),
            "test": int(y_test.shape[0])
        },
        "class_distribution_all": class_dist,
        "signal_dtype": str(X_train.dtype),
        "signal_min": float(X_train.min()),
        "signal_max": float(X_train.max()),
        "signal_mean": float(X_train.mean()),
        "signal_std": float(X_train.std()),
        "has_nan": bool(np.isnan(X_train).any()),
        "has_inf": bool(np.isinf(X_train).any()),
        "notes": [
            "Raw sensor channels are not individually accessible in this preprocessed format.",
            "Each window is a 512-timestep 1D signal — likely a single accelerometer magnitude or single axis.",
            "Original SisFall dataset has 9 sensor channels; only 1 is preserved here.",
            "Pre-split into train/val/test; no participant IDs available in binary files.",
            "Class weights suggest class imbalance with class 1 (pre_fall/fall) being rarest.",
            "Split methodology (participant-wise vs random) is not derivable from binary files alone."
        ]
    }

    out_file = OUTPUT_PATH / "dataset_inspection_report.json"
    with open(out_file, "w") as f:
        json.dump(report, f, indent=2)
    print(f"\n  Saved JSON report: {out_file}")
    return report


def main():
    X_train, X_val, X_test, y_train, y_val, y_test, class_weights = load_dataset()
    unique_labels, total_windows = inspect(X_train, X_val, X_test, y_train, y_val, y_test, class_weights)
    class_map = build_report(unique_labels, total_windows, class_weights, y_train, y_val, y_test)
    report = save_report(unique_labels, total_windows, class_weights, class_map,
                         X_train, y_train, y_val, y_test)

    print("\n" + "=" * 60)
    print("INSPECTION COMPLETE")
    print("=" * 60)
    print(f"  Classes found:   {len(unique_labels)}")
    print(f"  Class mapping:   {class_map}")
    print(f"  Total windows:   {total_windows:,}")
    print(f"  Window size:     512 timesteps")
    print(f"  ML approach:     Logistic Regression on extracted statistical features")
    print("=" * 60)

    return X_train, X_val, X_test, y_train, y_val, y_test, class_weights, class_map


if __name__ == "__main__":
    main()
