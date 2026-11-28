# FallGuard — System Architecture

**Version:** 1.0  |  **Date:** 2026-11-16

---

## 1. Overview

FallGuard uses a three-tier architecture:

1. **ML Layer** — Logistic Regression model trained on SisFall Enhanced, exported as joblib.
2. **Backend** — FastAPI application loading the model at startup, managing alerts in SQLite.
3. **Frontend** — Streamlit web application communicating with the backend over HTTP.

All components run locally on a single machine for the prototype.

---

## 2. Component Summary

| Component | Technology | Purpose |
|---|---|---|
| Data Loader | Python + NumPy | Load binary dataset files |
| Preprocessing | Python + NumPy | Prepare splits, merge train/val |
| Feature Extractor | Python + NumPy | Extract 16 statistical features per window |
| Trainer | scikit-learn | Fit StandardScaler + Logistic Regression; export joblib |
| Inference Module | scikit-learn + Joblib | Load pipeline; predict from window; return dict |
| Sensor Simulator | Python | Replay test-set windows; call inference; track incidents |
| Backend API | FastAPI + Uvicorn | REST endpoints; alert state machine |
| Alert Service | Python | Business logic for DETECTED → ACKNOWLEDGED state machine |
| Database | SQLAlchemy + SQLite | Persist incidents across sessions |
| Frontend | Streamlit | Elderly interface + Caregiver dashboard |

---

## 3. Data Flow

```
SisFall Binary Files
      │
      ▼
data_loader.py  ──►  preprocessing.py  ──►  feature_extraction.py
                                                    │
                                                    ▼
                                           train.py (LR + scaler)
                                                    │
                                                    ▼
                                    fall_detection_pipeline.joblib
                                                    │
      ┌─────────────────────────────────────────────┘
      ▼
backend/main.py (FastAPI)
   └── inference_service.py ──► FallDetector.predict_window()
   └── alert_service.py      ──► Incident CRUD (SQLite)
   └── routes.py             ──► REST API
            │
            ▼ HTTP (localhost:8000)
frontend/app.py (Streamlit)
   ├── Elderly Interface (monitoring status, countdown, cancel/confirm)
   └── Caregiver Dashboard (active alerts, history, acknowledge)
```

---

## 4. Technology Selection

| Choice | Rationale |
|---|---|
| Logistic Regression | Required by brief; interpretable; lightweight; 16 features × 300K samples fits in memory |
| scikit-learn Pipeline | Bundles scaler + classifier; prevents leakage during inference |
| joblib | Standard scikit-learn serialisation; fast load |
| FastAPI | Modern Python REST; async support; auto OpenAPI docs; fast development |
| SQLAlchemy + SQLite | Lightweight; no server required; persistent across restarts |
| Streamlit | Rapid Python-based frontend; no JS required; suitable for academic prototype |
| NumPy | Efficient batch feature extraction on large arrays |

---

## 5. ML Model Details

| Property | Value |
|---|---|
| Input | 512-value segment consumed by the legacy demo adapter |
| Feature extraction | 16 statistical features (see feature_extraction.py) |
| Scaling | StandardScaler (zero mean, unit variance) |
| Classifier | LogisticRegression(solver='lbfgs', C=1.0, max_iter=2000, class_weight='balanced') |
| Output | Predicted class label (0/1) + probability vector |
| Export | fall_detection_pipeline.joblib + metadata.json |

---

## 6. Alert State Machine

```
DETECTED ──► COUNTDOWN ──► CANCELLED   (user: I Am Fine)
                        ──► CONFIRMED   (user: Call for Help) ──► ALERTED
                        ──► EXPIRED     (30s timeout)         ──► ALERTED
ALERTED  ──► ACKNOWLEDGED (caregiver ack)
         ──► NO_RESPONSE  (5-min timeout)
```

---

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Health check |
| GET | /model/info | Model metadata |
| POST | /predict | Predict from 512-value window |
| POST | /simulate | Load test window by index; store incident if fall |
| GET | /incidents | All incidents |
| GET | /incidents/active | Unresolved incidents |
| GET | /incidents/{id} | Single incident |
| POST | /incidents/{id}/acknowledge | Caregiver acknowledges |
| POST | /incidents/{id}/cancel | Cancel as false alarm |
| POST | /incidents/{id}/confirm | Confirm emergency |

---

## 8. Limitations

- No physical sensor hardware; all data is replayed from pre-segmented binary files.
- No participant IDs in dataset; subject-independence of model cannot be guaranteed.
- SQLite is not suitable for concurrent multi-user production use.
- Streamlit is single-threaded; not suitable for real-time streaming without extensions.
- All notifications are simulated; no SMS, push, or phone capability.

## Intended devices

The watch concept has two screens: a normal time display and a possible-fall alert. The watch vibrates at alert onset and displays a 10-second demo countdown. A single physical side-button press during the countdown cancels the alert and returns the wearer to the clock. If the timer expires, the alert goes to the caregiver. The mobile caregiver concept prioritises the active alert, acknowledgement, device status and recent incidents. The Figma concepts sit outside the local FastAPI and Streamlit runtime.
