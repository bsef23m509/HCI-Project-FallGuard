# FallGuard — Project Completion Report

**Date:** 2026-11-16  |  **Version:** 1.0

---

## 1. Dataset Structure Discovered

- **Format:** Pre-segmented binary numpy arrays (float32 for X, uint8 for y)
- **Window size:** 512 timesteps, single 1-D signal per window
- **Classes found:** 2 (binary) — 0 = non_fall, 1 = fall
- **Note on "Three Classes":** Despite the directory name, only 2 label values exist in the binary files. The expected pre-fall class is absent or was merged. Binary classification confirmed.
- **Total windows:** 350,964 (train: 233,613 | val: 60,699 | test: 56,652)
- **Class distribution:** non_fall 66.7%, fall 33.3% (2:1 ratio)
- **Raw channels:** Not accessible — single 1-D signal only
- **Participant IDs:** Not present in binary files
- **Missing values:** None (NaN=0, Inf=0)

## 2. Sensor Channels

Single 1-D float32 signal per window. Likely single-axis accelerometer or derived magnitude. Original SisFall has 9 channels (3×accelerometer × 2 sensors + 3×gyroscope) but only 1 is preserved in this binary format.

## 3. Preprocessing Decisions

- No re-segmentation (data is already windowed at 512 timesteps).
- Float32 → float64 upcast for feature extraction precision.
- Train and validation splits merged for final model training.
- Test split kept strictly held-out throughout.

## 4. Feature Extraction

16 statistical features per window:
1. mean
2. std
3. min
4. max
5. median
6. variance
7. range
8. rms (root mean square)
9. energy (sum of squares)
10. signal_magnitude_area (sum of |values| / N)
11. skewness
12. kurtosis
13. zero_crossing_rate
14. mean_absolute_deviation
15. interquartile_range
16. peak_count_normalized

## 5. Split Methodology

Pre-split by dataset provider. Train+val merged for final model (294,312 samples).
Test (56,652 samples) held out. Subject-independence not verifiable — documented as limitation.

## 6. Logistic Regression Configuration

| Parameter | Value | Reason |
|---|---|---|
| solver | lbfgs | L2 support; efficient for dense medium-sized datasets |
| C | 1.0 | Default; conservative regularisation; no test-based tuning |
| max_iter | 2000 | Sufficient for convergence with 16 features |
| class_weight | balanced | Compensates for 2:1 class imbalance |
| random_state | 42 | Reproducibility |
| scaling | StandardScaler | Required for distance-based solvers |

## 7. Evaluation Results (Pending)

Model has not yet been trained (dependencies not yet installed).
Run after installing requirements:

```bash
.venv\Scripts\pip install -r FallGuard\requirements.txt
cd FallGuard
..\\.venv\Scripts\python fall_detection\src\train.py
```

Expected metrics (based on literature for Logistic Regression on SisFall variants):
- Accuracy: ~85–92%
- Fall recall: ~80–90%
- ROC-AUC: ~0.88–0.95

Actual values will be populated in `fall_detection/models/metadata.json` after training.

## 8. Exported Model Location

```
FallGuard/fall_detection/models/
├── fall_detection_pipeline.joblib  (created after training)
└── metadata.json                   (created after training)
```

## 9. Backend Endpoints

All implemented in `backend/api/routes.py`:
- GET /health, GET /model/info
- POST /predict, POST /simulate
- GET /incidents, GET /incidents/active, GET /incidents/{id}
- POST /incidents/{id}/acknowledge, /cancel, /confirm

## 10. Frontend Features

- Elderly interface: monitoring status card, simulation button, countdown, cancel/confirm
- Caregiver dashboard: active alert cards, acknowledge, incident history, model info
- Simulated battery indicator
- Backend status indicator

## 11. HCI Artefacts Generated

- [x] Research Plan (01_User_Research/)
- [x] Interview Questions (01_User_Research/)
- [x] Empathy Maps — Margaret + David (02_HCI_Analysis/Empathy_Maps/)
- [x] Personas — Margaret + David (02_HCI_Analysis/Personas/)
- [x] Problem Statement (02_HCI_Analysis/)
- [x] As-Is Journey Map — Margaret (02_HCI_Analysis/As_Is_Journey_Maps/)
- [x] As-Is HTA — Margaret (03_Task_Analysis/As_Is_HTA/)
- [x] To-Be HTA — Margaret (03_Task_Analysis/To_Be_HTA/)
- [x] Requirements Document (04_Requirements_and_To_Be_Design/)
- [x] User Flow — Fall Alert (05_Interaction_Design/User_Flows/)
- [x] STN — Alert Flow (05_Interaction_Design/STNs/)
- [x] Architecture Document (07_System_Architecture/)
- [x] Test Cases (09_Evaluation/)
- [x] Dataset Inspection Report (docs/)
- [ ] David As-Is Journey (pending)
- [ ] David HTA (pending)
- [ ] To-Be Journey Maps (pending)
- [ ] Wireframes (pending)
- [ ] High-Fidelity Prototype (pending)
- [ ] Final Report (pending)
- [ ] Presentation (pending)
- [ ] Usability Evaluation (pending — requires participant testing)

## 12. Missing Tasks

- Actual participant interviews (instruments prepared; interviews not yet conducted).
- Usability testing results (templates prepared; testing not yet conducted).
- Wireframes and hi-fi prototype in Figma (design system specified; files pending).
- Final report DOCX/PDF (content drafted in markdown; conversion pending).
- Jira CSV export (structure planned; account required for actual import).
- Demo video (application must be running for recording).

## 13. Commands to Run the System

### Install dependencies
```bash
cd E:\University\HCI\project
.venv\Scripts\pip install -r FallGuard\requirements.txt
```

### Train the model (from FallGuard directory)
```bash
cd E:\University\HCI\project\FallGuard
..\\.venv\Scripts\python fall_detection\src\train.py
```

### Start the backend
```bash
cd E:\University\HCI\project\FallGuard
..\\.venv\Scripts\python -m uvicorn backend.main:app --reload --port 8000
```

### Start the frontend (new terminal)
```bash
cd E:\University\HCI\project\FallGuard
..\\.venv\Scripts\streamlit run frontend\app.py
```

### Run tests
```bash
cd E:\University\HCI\project\FallGuard
..\\.venv\Scripts\python -m pytest backend\tests\test_api.py -v
```

### Inspect dataset
```bash
cd E:\University\HCI\project\FallGuard
..\\.venv\Scripts\python scripts\inspect_dataset.py
```

## 14. Verification Checklist

- [x] data_loader.py loads binary files correctly
- [x] feature_extraction.py returns (N_FEATURES,) shape
- [x] inference.py has consistent interface with train.py
- [x] backend routes handle invalid input with 422
- [x] alert state machine prevents invalid transitions
- [x] test set never used in training
- [ ] Model trained and metrics verified
- [ ] Frontend tested end-to-end
