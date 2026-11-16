# FallGuard — Wearable-Based Fall Detection with Caregiver Dashboard

> **Undergraduate HCI Project** — simulation-based academic prototype.
> This is not a certified medical or safety device.

---

## Overview

FallGuard is a fall-detection simulation system that:

1. Replays pre-segmented windows from the **SisFall Enhanced** dataset to simulate a wearable sensor.
2. Classifies each window as **non_fall** or **fall** using a **Logistic Regression** model trained on 16 statistical features.
3. Manages a simulated alert flow with a countdown and false-alarm cancellation.
4. Provides two web interfaces: an **elderly monitoring screen** and a **caregiver dashboard**.

---

## Quick Start

### 1. Install dependencies

```bash
.venv\Scripts\pip install -r requirements.txt
```

### 2. Train the model (run from project root)

```bash
cd FallGuard
..\\.venv\Scripts\python -m fall_detection.src.train
```

This writes `fall_detection/models/fall_detection_pipeline.joblib` and `metadata.json`.

### 3. Start the FastAPI backend

```bash
..\\.venv\Scripts\python -m uvicorn backend.main:app --reload --port 8000
```

API docs available at: `http://localhost:8000/docs`

### 4. Start the Streamlit frontend

```bash
..\\.venv\Scripts\streamlit run frontend/app.py
```

Opens at: `http://localhost:8501`

---

## Dataset

- **Source:** SisFall Enhanced (Three Classes) — preprocessed binary arrays
- **Location:** `../SisFall-Enhanced/Three Classes/`
- **Format:** `x_train_3`, `x_val_3`, `x_test_3` (float32) + matching `y_*` (uint8)
- **Window size:** 512 timesteps, single 1-D signal
- **Classes:** 0 = non_fall, 1 = fall
- **Total windows:** 350,964

> **Limitation:** Raw multi-channel sensor data is unavailable in this binary format.
> Each window is a single 1-D signal (likely accelerometer magnitude or single axis).
> No participant IDs are present; the original split methodology is unknown.

---

## Model

| Property | Value |
|---|---|
| Algorithm | Logistic Regression (scikit-learn) |
| Features | 16 statistical features per window |
| Scaling | StandardScaler |
| Class weight | balanced (2:1 non_fall:fall ratio) |
| Solver | lbfgs |
| Regularisation | L2, C=1.0 |
| Random seed | 42 |

Feature list: mean, std, min, max, median, variance, range, rms, energy,
signal_magnitude_area, skewness, kurtosis, zero_crossing_rate,
mean_absolute_deviation, interquartile_range, peak_count_normalized.

---

## Directory Structure

```
FallGuard/
├── requirements.txt
├── README.md
├── fall_detection/
│   ├── src/
│   │   ├── data_loader.py          # loads binary dataset
│   │   ├── preprocessing.py        # prepares splits
│   │   ├── feature_extraction.py   # 16 statistical features
│   │   ├── train.py                # LR training + export
│   │   ├── inference.py            # FallDetector class
│   │   └── simulator.py            # window-replay simulator
│   ├── models/                     # exported joblib + metadata.json
│   ├── notebooks/                  # logistic_regression_training.ipynb
│   └── results/                    # evaluation outputs
├── backend/
│   ├── main.py                     # FastAPI app
│   ├── api/routes.py               # API endpoints
│   ├── services/
│   │   ├── inference_service.py
│   │   └── alert_service.py
│   └── database/
│       ├── db.py
│       └── models.py
├── frontend/
│   └── app.py                      # Streamlit UI
├── 01_User_Research/               # HCI research instruments
├── 02_HCI_Analysis/                # Empathy maps, personas, journeys
├── 03_Task_Analysis/               # As-is and to-be HTAs
├── 04_Requirements_and_To_Be_Design/
├── 05_Interaction_Design/          # User flows and STNs
├── 06_Prototypes/                  # Wireframes and hi-fi designs
├── 07_System_Architecture/
├── 08_Implementation/
├── 09_Evaluation/
├── 10_User_Manual/
├── 11_Final_Report/
└── 12_Submission/
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| GET | `/model/info` | Model metadata and test metrics |
| POST | `/predict` | Predict from raw 512-value window |
| POST | `/simulate` | Load test-set window by index, predict, store incident |
| GET | `/incidents` | All incidents (most recent first) |
| GET | `/incidents/active` | Unresolved incidents |
| GET | `/incidents/{id}` | Single incident details |
| POST | `/incidents/{id}/acknowledge` | Caregiver acknowledges alert |
| POST | `/incidents/{id}/cancel` | Cancel as false alarm |
| POST | `/incidents/{id}/confirm` | Confirm emergency |

---

## Limitations

- Uses pre-segmented binary data with no raw sensor channels or participant IDs.
- Split methodology (participant-wise vs random) is not derivable from the binary files.
- Notifications are simulated; no real SMS, push, or phone calls.
- Single 1-D signal per window; original 9-channel SisFall data is not available here.
- Not validated on physical wearable hardware.
