# FallGuard — Software Requirements Specification

**Version:** 1.0  |  **Date:** 2026-11-16
**Status:** Draft

---

## 1. Introduction

FallGuard is a simulation-based fall detection prototype for an elderly user and their
family caregiver. It uses the SisFall Enhanced dataset and a Logistic Regression
classifier to demonstrate a wearable-to-dashboard monitoring flow.

---

## 2. Terminology

| Term | Definition |
|---|---|
| Fall | A movement window classified as fall by the model |
| Non-fall | A movement window classified as non_fall |
| Incident | A database record created when a fall is detected |
| Countdown | 30-second window for the elderly user to cancel a false alarm |
| Acknowledge | Caregiver action confirming they have received an alert |
| Window | A 512-timestep segment of sensor signal |

---

## 3. Functional Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| FR-01 | Load SisFall Enhanced binary data | Must | Dataset loads without error; correct shapes |
| FR-02 | Extract 16 statistical features per window | Must | Feature vector has shape (16,) per window |
| FR-03 | Train Logistic Regression pipeline | Must | Model trains; test accuracy reported |
| FR-04 | Export joblib pipeline + metadata.json | Must | Files exist; backend loads them |
| FR-05 | Predict from 512-value sensor window | Must | POST /predict returns class and probability |
| FR-06 | Simulate replay of test-set windows | Must | POST /simulate advances window index; stores incident if fall |
| FR-07 | Store incidents in SQLite | Must | Incidents persist across backend restarts |
| FR-08 | Return all incidents via API | Must | GET /incidents returns sorted list |
| FR-09 | Return active (unresolved) incidents | Must | GET /incidents/active filters correctly |
| FR-10 | Acknowledge incident via API | Must | POST /incidents/{id}/acknowledge sets ACKNOWLEDGED |
| FR-11 | Cancel incident (false alarm) | Must | POST /incidents/{id}/cancel sets CANCELLED |
| FR-12 | Confirm incident (emergency) | Must | POST /incidents/{id}/confirm sets ALERTED |
| FR-13 | Elderly interface shows monitoring status | Must | Status card updates on each prediction |
| FR-14 | Countdown with cancellation button | Must | 30-second countdown; "I Am Fine" cancels |
| FR-15 | Caregiver dashboard shows active alerts | Must | Alert cards visible; acknowledge button works |
| FR-16 | Incident history in caregiver view | Must | History shows last 20 incidents with status |
| FR-17 | Simulated battery indicator | Should | Battery % shown in sidebar and incident card |
| FR-18 | Model info endpoint | Should | GET /model/info returns metadata |
| FR-19 | Health endpoint | Must | GET /health returns {"status":"ok"} |

---

## 4. Non-Functional Requirements

| ID | Requirement | Measure |
|---|---|---|
| NFR-01 | API response time | < 500 ms for /predict on laptop CPU |
| NFR-02 | Frontend page load | < 3 seconds on localhost |
| NFR-03 | Model reproducibility | Fixed seed 42; same results each run |
| NFR-04 | Data leakage prevention | Test set never used in training |
| NFR-05 | Accessibility — text size | Elderly interface: min 20px body text, 32px headings |
| NFR-06 | Accessibility — touch targets | Min 48×48 px buttons in elderly interface |
| NFR-07 | Accessibility — colour contrast | WCAG 2.2 AA minimum (4.5:1 body, 3:1 large text) |
| NFR-08 | Non-colour status | Status conveyed by text + icon, not colour alone |
| NFR-09 | Model transparency | Probabilities clearly labelled as uncalibrated |
| NFR-10 | Privacy disclosure | System described as simulation; no real data transmitted |

---

## 5. MoSCoW Prioritisation

**Must have:**
- FR-01 through FR-16, FR-19
- NFR-01 through NFR-10

**Should have:**
- FR-17, FR-18
- Jupyter notebook with training walkthrough

**Could have:**
- Three-class classification (blocked: data only has 2 classes)
- Figma high-fidelity prototype
- Multi-participant Jira tracking

**Won't have (current version):**
- Physical hardware integration
- Real push notifications
- Cloud deployment
- Multi-user care management

---

## 6. Use Cases (Summary)

| ID | Name | Actor |
|---|---|---|
| UC-01 | View monitoring status | Elderly user |
| UC-02 | Run sensor simulation | Elderly user / System |
| UC-03 | Detect potential fall | System |
| UC-04 | Start confirmation countdown | System |
| UC-05 | Cancel false alarm | Elderly user |
| UC-06 | Confirm emergency | Elderly user |
| UC-07 | Countdown expiry — auto-alert | System |
| UC-08 | View active alerts | Caregiver |
| UC-09 | Acknowledge alert | Caregiver |
| UC-10 | View incident history | Caregiver |
| UC-11 | View device status | Caregiver |
| UC-12 | Handle sensor failure | System |

---

## 7. User Stories

| ID | Story | Persona | Priority |
|---|---|---|---|
| US-01 | As Margaret, I want to see my monitoring status so I know the system is working | Elderly | Must |
| US-02 | As Margaret, I want to cancel a false alarm in one tap so my son doesn't panic | Elderly | Must |
| US-03 | As Margaret, I want 30 seconds to cancel before an alert is sent so I am not embarrassed | Elderly | Must |
| US-04 | As Margaret, I want to confirm an emergency so help comes even if I cannot call | Elderly | Must |
| US-05 | As David, I want immediate alerts so I know when his mother may have fallen | Caregiver | Must |
| US-06 | As David, I want to know the confidence level of an alert so I can judge severity | Caregiver | Must |
| US-07 | As David, I want to acknowledge an alert in one tap so the system knows I responded | Caregiver | Must |
| US-08 | As David, I want to see incident history so I can identify patterns | Caregiver | Should |
| US-09 | As David, I want to see the device battery so I know if monitoring is reliable | Caregiver | Should |
