# FallGuard — System architecture

**Edition:** 28 November 2026

## Desktop simulation

SisFall-derived replay inputs → Logistic Regression demo trigger → FastAPI incident logic → Streamlit views. FastAPI uses SQLAlchemy and SQLite to persist incidents, cancellation, acknowledgement and caregiver notes. The replay adapter steps through a curated 30-input sequence. The classifier supplies repeatable events for the interaction demo.

| Component | Role |
|---|---|
| SisFall-derived files | Local replay source. The verified source uses one-hot label rows; the retained demo adapter consumes legacy 512-value input segments. |
| scikit-learn + joblib | Loads StandardScaler and Logistic Regression for inference. The model has no validated fall-detection performance. |
| FastAPI + SQLite | Handles status, replay, cancellation, confirmation and acknowledgement. SQLite preserves outcomes locally. |
| Streamlit | My Monitoring, Caregiver Dashboard, Incident History, Device Simulator and About. The monitoring fragment polls about every second, and the caregiver fragment about every five seconds. |

FastAPI evaluates the 10-second demo countdown on a status request. A confirmed desktop emergency sets ALERTED and records the confirmation timestamp. A caregiver acknowledgement stores ACKNOWLEDGED and the optional note. The application lacks background escalation and a wired caregiver-response timeout. The test record documents the late-cancellation edge case.

## Intended watch and phone

A physical motion sensor would trigger a watch alert with vibration and a countdown. One raised side button cancels it before escalation. The deployed design needs a service that enforces the cancellation deadline, creates one incident when escalation occurs, and sends push to the intended caregiver. Tapping the notification should open that incident on the phone. The app must still show the incident if the phone suppresses notifications.

A later prototype can start with phone motion sensors or an accelerometer/gyroscope board. Select hardware based on access, sampling, battery budget, tactile controls and supervision constraints. Compare a simple threshold baseline with a simple classifier using correctly paired data before making sensing claims. Secure identity, role-based access, delivery instrumentation and device reliability belong to that build.

## Key interfaces

| Route | Use in the desktop demo |
|---|---|
| GET /health, /model/info | Service health and demo model information |
| GET /device, /status | Simulated device and current monitoring state |
| GET /simulate/demo-windows, POST /simulate | Curated sequence metadata and replay |
| GET /incidents, /incidents/active | Query saved or unresolved incidents |
| POST /incidents/{id}/cancel, /confirm, /acknowledge | Record an alert action |

See the architecture diagrams for the local and intended device paths. Phone delivery, physical hardware and end-to-end alert latency are separate from local polling and SQLite persistence.
