# FallGuard — Dataset Inspection Report

**Dataset:** SisFall Enhanced (Three Classes — Preprocessed Binary)
**Inspection date:** 2026-11-16
**Inspected by:** `scripts/inspect_dataset.py`

---

## 1. Dataset Location

```
SisFall-Enhanced/
└── Three Classes/
    ├── x_train_3    (478 MB, float32)
    ├── x_val_3      (124 MB, float32)
    ├── x_test_3     (116 MB, float32)
    ├── y_train_3    (234 KB, uint8)
    ├── y_val_3       (61 KB, uint8)
    ├── y_test_3      (57 KB, uint8)
    └── weights_3.txt (3 float values)
```

---

## 2. Format

The dataset is stored as raw binary numpy arrays.

- **X files:** `float32` values packed sequentially.
  Each sample occupies exactly 512 consecutive float32 values (2048 bytes).
- **Y files:** `uint8` integer labels, one byte per sample.
- **Window size:** 512 timesteps per sample.

Reshaping: `X = np.frombuffer(..., dtype=np.float32).reshape(n_samples, 512)`

---

## 3. Available Sensor Information

| Property | Value |
|---|---|
| Channels per window | 1 (single 1-D signal) |
| Timesteps per window | 512 |
| Signal dtype | float32 |
| Sampling rate | Unknown (not in binary files) |
| Signal interpretation | Likely single-axis accelerometer or magnitude |

> **Important limitation:** The original SisFall dataset contains 9 sensor channels
> (3-axis accelerometer × 2 sensors + 3-axis gyroscope). This binary version preserves
> only a single derived or raw signal channel. Individual axes are not accessible.
> No participant or recording IDs are stored in the binary files.

---

## 4. Sample Counts

| Split | Windows |
|---|---|
| Train | 233,613 |
| Validation | 60,699 |
| Test | 56,652 |
| **Total** | **350,964** |

---

## 5. Class Labels

| Label | Class name | Count (all splits) | Proportion |
|---|---|---|---|
| 0 | non_fall | 233,976 | 66.7 % |
| 1 | fall | 116,988 | 33.3 % |

> The file name "Three Classes" and weights file contain 3 entries, but inspection
> confirms **only 2 unique label values exist (0 and 1)**. The expected third class
> (pre_fall) is absent or was merged. Binary classification is confirmed.

**Class weight file (weights_3.txt):**

| Index | Weight |
|---|---|
| 0 | 33.48 |
| 1 | 107.67 |
| 2 | 1.00 |

The third weight (index 2, weight 1.0) appears to represent the most frequent class
(non_fall in some re-mapping). The exact original mapping is undocumented.
We use `class_weight='balanced'` in scikit-learn instead of these weights.

---

## 6. Signal Statistics (X_train)

| Statistic | Value |
|---|---|
| min | −2.74 |
| max | +1.89 |
| mean | −0.031 |
| std | 0.105 |
| NaN | 0 |
| Inf | 0 |

The signal is approximately zero-centred with small variance, consistent with
a normalised or pre-filtered accelerometer signal.

---

## 7. Missing Values

No NaN or Inf values detected.

---

## 8. Split Methodology

The dataset is pre-split by the original provider. Participant IDs are not stored
in the binary files. It is not possible to verify whether the split is participant-wise
(subject-independent) or random. This is acknowledged as a limitation in the
model evaluation.

---

## 9. Pre-fall Label

A "pre-fall" class was expected from the "Three Classes" naming but **does not appear**
in the data. Only two labels (0 and 1) are present. The model is therefore binary:
non_fall vs. fall.

---

## 10. Dataset Attribution

Original SisFall dataset: Sucerquia, A. et al. (2017). SisFall: A Fall and Movement
Dataset. Sensors, 17(1), 198. https://doi.org/10.3390/s17010198

Enhanced/preprocessed version sourced from Kaggle (nvnikhil0001/sisfall-enhanced).
Used for academic research purposes only.

---

## 11. Proposed ML Pipeline

Given the binary format:

1. Load X (512-timestep windows) and y (binary labels) for each split.
2. Extract 16 statistical features per window (no re-segmentation needed).
3. Apply StandardScaler on training features.
4. Train Logistic Regression with `class_weight='balanced'`.
5. Evaluate on held-out test set.
6. Export sklearn Pipeline (scaler + classifier) via joblib.

Feature extraction replaces raw 512-timestep signal with 16 interpretable features:
mean, std, min, max, median, variance, range, rms, energy, signal_magnitude_area,
skewness, kurtosis, zero_crossing_rate, mean_absolute_deviation,
interquartile_range, peak_count_normalized.
