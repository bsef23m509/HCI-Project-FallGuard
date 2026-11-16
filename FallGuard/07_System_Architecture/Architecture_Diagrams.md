# FallGuard — System Architecture Diagrams

**Document:** ARCH-DIAG-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Date:** November 2026  
**Format:** Mermaid diagrams (render in GitHub, VS Code with Mermaid extension, or mermaid.live)

---

## 1. System Architecture Diagram

High-level overview showing all system components and their relationships.

```mermaid
graph TD
    subgraph Data["📂 Data Layer"]
        DS[(SisFall Enhanced\nDataset\nbinary files)]
    end

    subgraph ML["🧠 ML Pipeline (offline)"]
        PP[Preprocessing\nsrc/preprocessing.py]
        FE[Feature Extraction\nsrc/feature_extraction.py\n16 statistical features]
        TR[Logistic Regression\nTraining\nsrc/train.py]
        MDL[(fall_detection_pipeline\n.joblib\n+ metadata.json)]
    end

    subgraph BE["⚙️ Backend (FastAPI, port 8000)"]
        IS[Inference Service\nservices/inference_service.py]
        AS[Alert Service\nservices/alert_service.py]
        DTSVC[Data Service\nservices/data_service.py\nlru_cache]
        RT[API Routes\napi/routes.py]
        DB[(SQLite DB\nfallguard.db\nIncidents table)]
    end

    subgraph FE_APP["🖥️ Frontend (Streamlit, port 8501)"]
        MON[My Monitoring\napp_pages/monitoring.py\nfrag 1s]
        CGV[Caregiver Dashboard\napp_pages/caregiver.py\nfrag 5s]
        HIST[Incident History\napp_pages/history.py]
        SIM[Device Simulator\napp_pages/simulator.py\nfrag 0.5s]
        ABOUT[About\napp_pages/about.py]
    end

    DS -->|binary window data| PP
    PP --> FE
    FE --> TR
    TR --> MDL

    MDL -->|loaded at startup| IS
    DS -->|test split cached| DTSVC

    IS --> RT
    AS --> RT
    DTSVC --> RT
    RT --> DB
    DB --> RT

    RT <-->|HTTP REST| MON
    RT <-->|HTTP REST| CGV
    RT <-->|HTTP REST| HIST
    RT <-->|HTTP REST| SIM
    RT <-->|HTTP REST| ABOUT
```

---

## 2. Component Diagram

Internal structure showing modules within each layer.

```mermaid
graph LR
    subgraph Frontend["Frontend (Streamlit)"]
        APP[app.py\nst.navigation entry point]
        API_H[app_pages/_api.py\nHTTP helpers\nbackend_alive\napi_get / api_post]
        MON2[monitoring.py]
        CGV2[caregiver.py]
        HIST2[history.py]
        SIM2[simulator.py]
        ABOUT2[about.py]
        APP --> MON2
        APP --> CGV2
        APP --> HIST2
        APP --> SIM2
        APP --> ABOUT2
        MON2 --> API_H
        CGV2 --> API_H
        HIST2 --> API_H
        SIM2 --> API_H
        ABOUT2 --> API_H
    end

    subgraph Backend["Backend (FastAPI)"]
        MAIN[main.py\napp startup\nmodel pre-load]
        ROUTES[api/routes.py\nALL endpoints]
        INF[services/inference_service.py\nrun_prediction\nget_model_info]
        ALS[services/alert_service.py\ncreate_incident\ncancel / confirm\nacknowledge]
        DATSVC[services/data_service.py\nget_test_data lru_cache\nget_demo_window_indices]
        DBMOD[database/models.py\nIncident SQLAlchemy model]
        DBSESS[database/db.py\nSession factory\ncreate_tables]
        JOBLIB[(fall_detection_pipeline.joblib)]
        SQLITE[(fallguard.db)]
        MAIN --> ROUTES
        ROUTES --> INF
        ROUTES --> ALS
        ROUTES --> DATSVC
        ALS --> DBMOD
        DBMOD --> DBSESS
        DBSESS --> SQLITE
        INF --> JOBLIB
        DATSVC --> SQLITE
    end

    API_H <-->|HTTP| ROUTES
```

---

## 3. Data Flow Diagram — Full Alert Sequence

Sequence of messages from sensor simulation to caregiver acknowledgement.

```mermaid
sequenceDiagram
    actor David as David (Caregiver)
    actor Margaret as Margaret (Elderly)
    participant SIM as Device Simulator<br/>(simulator.py)
    participant BE as FastAPI Backend<br/>(routes.py)
    participant INF as Inference Service
    participant DB as SQLite DB
    participant MON as My Monitoring<br/>(monitoring.py)
    participant CGV as Caregiver Dashboard<br/>(caregiver.py)

    Note over SIM: Auto-run active (0.5s/step)
    SIM->>BE: POST /simulate {window_index: 1234}
    BE->>INF: run_prediction(window_data)
    INF-->>BE: {predicted_class: "fall", confidence: 0.87, above_threshold: true}
    BE->>DB: INSERT Incident (status=DETECTED)
    DB-->>BE: Incident #7 created
    BE-->>SIM: {incident_created: {id:7, status:DETECTED}, prediction: {...}}

    Note over SIM: incident_created → set _go_monitor=True → st.rerun(scope=app)
    SIM->>MON: st.switch_page("app_pages/monitoring.py")

    loop Every 1 second (fragment)
        MON->>BE: GET /status
        BE->>DB: Query active incident
        DB-->>BE: Incident #7 (DETECTED, age=3s, remaining=7s)
        BE-->>MON: {monitoring_status: COUNTDOWN, countdown_seconds_remaining: 7}
        MON-->>Margaret: Show COUNTDOWN banner + progress bar + Cancel/Help buttons
    end

    alt Margaret cancels (within 10s)
        Margaret->>MON: Click "I'm OK — Cancel Alert"
        MON->>BE: POST /incidents/7/cancel
        BE->>DB: UPDATE Incident #7 status=CANCELLED
        DB-->>BE: OK
        BE-->>MON: {status: CANCELLED}
        MON-->>Margaret: Show NORMAL banner
    else Countdown expires (10s, no action)
        BE->>DB: UPDATE Incident #7 status=ALERTED (auto-escalation in _compute_status)
        Note over MON: Next GET /status returns ALERTED
        MON-->>Margaret: Show ALERTED banner
        loop Every 5 seconds (caregiver fragment)
            CGV->>BE: GET /incidents?limit=10 + GET /status
            BE-->>CGV: Incident #7 (ALERTED)
            CGV-->>David: Show active alert card
        end
        David->>CGV: Type note, click Acknowledge
        CGV->>BE: POST /incidents/7/acknowledge {caregiver_note: "Called — OK"}
        BE->>DB: UPDATE Incident #7 status=ACKNOWLEDGED
        DB-->>BE: {id:7, status:ACKNOWLEDGED, caregiver_note: "Called — OK"}
        BE-->>CGV: Acknowledged incident
        CGV-->>David: Show success message with note echo
    end
```

---

## 4. State Machine Diagram — Incident Lifecycle

```mermaid
stateDiagram-v2
    [*] --> DETECTED : POST /simulate\n(fall predicted,\nabove_threshold=true)

    DETECTED --> COUNTDOWN : GET /status\n(age < 10s)\n[computed state]

    COUNTDOWN --> CANCELLED : POST /incidents/{id}/cancel\n(user clicks "I'm OK")

    COUNTDOWN --> CONFIRMED : POST /incidents/{id}/confirm\n(user clicks "Get Help Now"\n+ confirms two-step)

    COUNTDOWN --> ALERTED : GET /status\n(age >= 10s, auto-escalation\nin _compute_status)

    CONFIRMED --> ALERTED : alert_service.confirm_incident\nsets status=ALERTED

    ALERTED --> ACKNOWLEDGED : POST /incidents/{id}/acknowledge\n(caregiver acknowledges\nwith optional note)

    ALERTED --> NO_RESPONSE : [Future: scheduled job\nafter timeout with no ACK]

    CANCELLED --> [*] : Terminal state
    ACKNOWLEDGED --> [*] : Terminal state
    NO_RESPONSE --> [*] : Terminal state

    note right of DETECTED
        Created in DB with\nstatus=DETECTED\nand created_at timestamp
    end note

    note right of COUNTDOWN
        Not stored in DB —\ncomputed from timestamp\nin GET /status each call
    end note

    note right of ALERTED
        Updated in DB when\nauto-escalation fires or\nuser confirms emergency
    end note
```

---

## 5. Technology Stack

| Layer | Component | Technology | Version | Rationale |
|---|---|---|---|---|
| **ML — Data** | Dataset | SisFall Enhanced | — | Published benchmark dataset for fall detection |
| **ML — Model** | Classifier | Scikit-learn Logistic Regression | 1.6+ | Lightweight, interpretable, no GPU required |
| **ML — Pipeline** | Scaling | StandardScaler (Scikit-learn) | 1.6+ | Required for LR convergence with varied feature magnitudes |
| **ML — Serialisation** | Model export | Joblib | 1.4+ | Standard scikit-learn persistence format |
| **ML — Libraries** | Data processing | NumPy, Pandas | 2.5+, 2.0+ | Industry standard; numpy for binary data loading |
| **ML — Visualisation** | Charts | Matplotlib | 3.9+ | Used for training evaluation plots in results/ |
| **Backend — Framework** | REST API | FastAPI | 0.115+ | Modern, async, automatic OpenAPI docs |
| **Backend — Server** | ASGI server | Uvicorn | 0.34+ | Standard FastAPI deployment server |
| **Backend — Validation** | Schema | Pydantic v2 | 2.0+ | Bundled with FastAPI; strict input validation |
| **Backend — Database** | Persistence | SQLite | 3.x | Zero-config, file-based; appropriate for prototype |
| **Backend — ORM** | DB access | SQLAlchemy | 2.0+ | Type-safe queries, session management |
| **Frontend — Framework** | UI | Streamlit | 1.67+ | Rapid Python-native UI; multi-page navigation support |
| **Frontend — HTTP** | API calls | Requests | 2.32+ | Simple synchronous HTTP client for API communication |
| **Frontend — Data** | Tables/Charts | Pandas, Altair | 2.0+, 5.x | Streamlit-native data display and charting |
| **Dev — Language** | All layers | Python | 3.11+ | Consistent language across ML, backend, frontend |
| **Dev — Environment** | Package mgmt | pip + venv | — | Lightweight, no additional tooling required |
| **Dev — Version Control** | SCM | Git | — | Standard version control |

---

## 6. Deployment Architecture

```
Local machine (single host, development/demo)
├── Python venv (.venv/)
├── Process 1: uvicorn backend.main:app --port 8000
│   └── Loads: fall_detection/models/fall_detection_pipeline.joblib (once)
│   └── Connects to: fallguard.db (SQLite file)
│   └── Reads: SisFall-Enhanced/Three Classes/x_test_3, y_test_3 (cached)
└── Process 2: streamlit run frontend/app.py --server.port 8501
    └── Connects to: http://localhost:8000 (REST API)
```

No cloud, containerisation, or external services required. The entire system runs on a standard laptop for demonstration purposes.
