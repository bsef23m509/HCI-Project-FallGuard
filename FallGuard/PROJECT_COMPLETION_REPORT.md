# FallGuard — Project Completion Report

**Version:** 3.0 · HCI demonstration scope

---

## 1. Project Scope

The browser demo uses SisFall-derived inputs and a Logistic Regression component to trigger simulated alerts. The classifier has not been validated for fall detection.

## 2. Intended Workflow

The watch concept has two screens: a normal time display and a possible-fall alert. The watch vibrates at alert onset and displays a 10-second demo countdown. A single physical side-button press during the countdown cancels the alert and returns the wearer to the clock. On expiry, the proposed phone notification opens the active caregiver alert. The mobile concept prioritises acknowledgement before device status and recent incidents. The desktop Streamlit application demonstrates interaction states and SQLite-backed history. Watch vibration and notifications are design behaviours in the Figma concept.

## 3. Evaluation

Heuristic inspection, an HCI evaluation plan and functional test cases support the project. Participant interviews and usability sessions are prospective study materials.

## 5. Model File

```
FallGuard/fall_detection/models/
├── fall_detection_pipeline.joblib   (1,809 bytes — scaler + 16-feature LR)
└── metadata.json                    (demo model metadata)
```

## 6. Backend API Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | /health | Service health check |
| GET | /model/info | Demo model metadata |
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
| About & Model | app_pages/about.py | Project overview and simulation scope |

**Key design decisions:**
- Countdown managed entirely server-side: `GET /status` computes remaining seconds from incident creation timestamp
- No `while` loops or `time.sleep + st.rerun` patterns anywhere
- State derived from database — no separate state table needed
- `data_service.get_test_data()` caches 116 MB test set via `@lru_cache` (loaded once)

## 8. HCI Artefacts — Complete Status

### 01 User Research
- [x] Research Plan
- [x] Scenario-based interview guide prepared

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
- [x] **Heuristic Evaluation Report** (Nielsen’s ten heuristics and two supplementary checks) ← new
- [x] Prepared think-aloud and SUS instruments

### 09 Evaluation (Technical)
- [x] Test Cases
- [x] Backend API checks and a documented simulation scope

### 10 User Manual
- [x] User Manual

## 9. Outstanding Items

| Item | Effort | Notes |
|---|---|---|
| Figma prototype wiring | Medium | [Watch and phone storyboard](https://www.figma.com/design/lB5Bhsu7uRiuXY0BfwVERg/FallGuard-HCI-Prototype?node-id=17-2) is on the existing Figma canvas. Interactive connections are pending. The mobile notification entry point is documented as a required part of the intended design. |
| Presentation review | Low | Review the revised HCI demo story and add final captures if required |
| Mobile notification delivery | Future implementation | The design specifies escalation, cancellation suppression and opening the incident from a phone notification. The local demo shows the alert in the dashboard. |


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
- [x] Classifier artifact available for local simulation
- [x] Frontend multi-page app running without errors
- [x] Server-side countdown via GET /status
- [x] Dataset cached (lru_cache) — not reloaded per request
- [x] All fragment-based auto-refresh patterns verified
