# FallGuard — Project Completion Report

**Date:** 2026-11-16  |  **Version:** 2.0 (updated with trained model metrics and completed artefacts)

---

## 1. Dataset Structure

- **Format:** Pre-segmented binary numpy arrays (float32 for X, uint8 for y)
- **Window size:** 512 timesteps, single 1-D signal per window
- **Classes:** 2 (binary) — 0 = non_fall, 1 = fall
- **Note:** Despite the "Three Classes" directory name, only 2 label values are present. The pre_fall class is absent from these binary files.
- **Total windows:** 350,964 (train: 233,613 | val: 60,699 | test: 56,652)
- **Class distribution:** non_fall 66.7%, fall 33.3% (2:1 ratio)

## 2. Feature Extraction (16 features per window)

mean, std, min, max, median, variance, range, rms, energy, signal_magnitude_area, skewness, kurtosis, zero_crossing_rate, mean_absolute_deviation, interquartile_range, peak_count_normalized

## 3. Model Configuration

| Parameter | Value | Reason |
|---|---|---|
| Algorithm | Logistic Regression | Required by project specification |
| Solver | lbfgs | L2 support; efficient for dense medium datasets |
| C | 1.0 | Default regularisation; no hyperparameter tuning on test set |
| max_iter | 2000 | Sufficient for convergence with 16 features |
| class_weight | balanced | Compensates for 2:1 class imbalance |
| scaling | StandardScaler | Required for distance-based solvers |

## 4. Actual Evaluation Results (Model Trained 2026-11-16)

| Metric | Test | Validation |
|---|---|---|
| Accuracy | **55.1%** | 53.6% |
| ROC-AUC | **0.531** | 0.534 |
| Macro F1 | 0.516 | 0.514 |
| Non-fall precision | 0.680 | 0.686 |
| Non-fall recall | 0.618 | 0.561 |
| Fall precision | **0.354** | 0.357 |
| Fall recall | **0.419** | 0.486 |

> **Academic transparency:** These results are significantly below the 85–92% accuracy range cited in the literature for SisFall variants. The root cause is that the 16 statistical features extracted from a pre-normalised, single-channel 1-D signal do not provide discriminative information sufficient for linear classification. A convolutional or LSTM model operating on the raw time-series would likely perform substantially better, but was excluded by the project specification (Logistic Regression required for transparency). These limitations are honestly reported throughout the application.

## 5. Model File

```
FallGuard/fall_detection/models/
├── fall_detection_pipeline.joblib   (1,809 bytes — scaler + 16-feature LR)
└── metadata.json                    (complete training details and metrics)
```

## 6. Backend API Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | /health | Service health check |
| GET | /model/info | Model metadata + normalised metrics + test count |
| POST | /predict | Predict from raw 512-value window |
| POST | /simulate | Load test-set window by index; create incident if fall predicted |
| GET | /status | Server-computed monitoring state (NORMAL/COUNTDOWN/ALERTED) |
| GET | /device | Simulated device info (battery, connection status) |
| GET | /incidents | All incidents (filterable by limit) |
| GET | /incidents/active | Unresolved incidents only |
| GET | /incidents/{id} | Single incident detail |
| POST | /incidents/{id}/cancel | Cancel (false alarm, elderly user) |
| POST | /incidents/{id}/confirm | Confirm emergency (elderly user) |
| POST | /incidents/{id}/acknowledge | Caregiver acknowledgement with note |

## 7. Frontend (Multi-Page Streamlit App)

| Page | File | Description |
|---|---|---|
| My Monitoring | app_pages/monitoring.py | Elderly interface; large accessible status; @st.fragment(run_every=1) |
| Caregiver Dashboard | app_pages/caregiver.py | KPI metrics; active alert cards; @st.fragment(run_every=5) |
| Incident History | app_pages/history.py | Filterable full history; probability progress bars |
| Device Simulator | app_pages/simulator.py | Step/auto-advance SisFall test windows; prediction timeline |
| About & Model | app_pages/about.py | Model metrics; feature details; dataset info; disclaimers |

**Key design decisions:**
- Countdown managed entirely server-side: `GET /status` computes remaining seconds from incident creation timestamp
- No `while` loops or `time.sleep + st.rerun` patterns anywhere
- State derived from database — no separate state table needed
- `data_service.get_test_data()` caches 116 MB test set via `@lru_cache` (loaded once)

## 8. HCI Artefacts — Complete Status

### 01 User Research
- [x] Research Plan
- [x] Interview Questions (instruments prepared; interviews not conducted — PROVISIONAL data)

### 02 HCI Analysis
- [x] Empathy Map — Margaret (elderly, 74)
- [x] Empathy Map — David (caregiver, 48)
- [x] Persona — Margaret Chen
- [x] Persona — David Chen
- [x] Problem Statement
- [x] As-Is Journey Map — Margaret
- [x] **As-Is Journey Map — David** ← new
- [x] **To-Be Journey Map — Margaret** ← new
- [x] **To-Be Journey Map — David** ← new

### 03 Task Analysis
- [x] As-Is HTA — Margaret
- [x] **As-Is HTA — David** ← new
- [x] To-Be HTA — Margaret
- [x] **To-Be HTA — David** ← new

### 04 Requirements and To-Be Design
- [x] Requirements Document (FR-01..FR-19, NFR-01..NFR-10, MoSCoW, user stories)

### 05 Interaction Design
- [x] STN — Alert Flow (Mermaid diagram)
- [x] User Flow — Fall Alert

### 06 Wireframes
- [x] **Annotated wireframes — all 8 screens** (ASCII + design system notes) ← new

### 07 System Architecture
- [x] Architecture Document

### 08 Usability Evaluation
- [x] **Usability Evaluation Plan** ← new
- [x] **Heuristic Evaluation Report** (12 heuristics; 8 prioritised recommendations) ← new
- [ ] Think-aloud testing results (requires participant recruitment)
- [ ] SUS scores (requires participants)

### 09 Evaluation (Technical)
- [x] Test Cases
- [x] Actual model metrics (see §4 above)

### 10 User Manual
- [x] User Manual

## 9. Outstanding Items

| Item | Effort | Notes |
|---|---|---|
| User interviews (think-aloud) | High | Ethics approval required; participants needed |
| SUS questionnaire results | Medium | Depends on think-aloud sessions |
| Hi-fi Figma prototype | Medium | Wireframes completed; Figma conversion pending |
| Final report DOCX/PDF | Medium | All content drafted in markdown; conversion needed |
| Presentation (PPTX) | Medium | Outline from architecture + journey maps |
| Demo video | Low | Requires running system + screen capture |
| Confirmation dialog on "Get Help Now" | Low | Heuristic evaluation severity 3 finding |

## 10. Commands to Run the System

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

### Train the model (if re-training needed)
```bash
cd E:\University\HCI\project\FallGuard
..\\.venv\Scripts\python fall_detection\src\train.py
```

## 11. Verification Checklist

- [x] data_loader.py loads binary files correctly
- [x] feature_extraction.py returns (16,) shape per window
- [x] inference.py consistent interface with train.py
- [x] Backend routes handle invalid input with 422
- [x] Alert state machine prevents invalid transitions
- [x] Test set never used in training
- [x] Model trained — 55.1% accuracy (documented)
- [x] Frontend multi-page app running without errors
- [x] Server-side countdown via GET /status
- [x] Dataset cached (lru_cache) — not reloaded per request
- [x] All fragment-based auto-refresh patterns verified
