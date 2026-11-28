# FallGuard — Wearable-Based Fall Detection with Caregiver Dashboard

> **Undergraduate HCI Project** — simulation-based academic prototype.
> This is not a certified medical or safety device.

---

## Overview

FallGuard is a fall-detection simulation system that:

1. Replays **SisFall-derived inputs** to simulate a wearable sensor.
2. Uses a **Logistic Regression** component to trigger demo events.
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

## Simulation scope

The browser demo uses SisFall-derived inputs and a Logistic Regression component to trigger simulated alerts. The classifier has not been validated for fall detection. The runtime uses the local files in SisFall-Enhanced/Three Classes. Use the existing model artifact and demo inputs to present the interaction. The requirements and final report document the scope. See the [watch and phone concept frames](06_Prototypes/High_Fidelity/Wearable_and_Mobile/Wearable_and_Mobile_Concepts.md).

The watch concept has two screens: a normal time display and a possible-fall alert. The watch vibrates at alert onset and displays a 10-second demo countdown. A single physical side-button press during the countdown cancels the alert and returns the wearer to the clock. If the timer expires, the alert goes to the caregiver. The mobile caregiver concept prioritises the active alert, acknowledgement, device status and recent incidents. The watch and mobile screens represent the intended design. The runnable application is a local browser demonstration.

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
| GET | `/model/info` | Simulation model metadata |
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

- Uses local SisFall-derived data through a legacy demo adapter.
- Notifications are simulated; no real SMS, push, or phone calls.
- Not validated on physical wearable hardware.
