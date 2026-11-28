# FallGuard — Test Plan

**Document:** TP-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Date:** November 2026  
**Author:** M. Adil Nadeem (BSEF23M509)

---

## 1. Introduction

This test plan covers functional, usability, accessibility, integration, and regression testing for the FallGuard prototype. It maps test cases to requirements and use cases defined in the Requirements Document.

**Scope:** The FallGuard local prototype consisting of:
- Python ML inference pipeline (`fall_detection/src/`)
- FastAPI backend (`backend/`)
- Streamlit frontend (`frontend/`)
- Alert flow from fall prediction to caregiver acknowledgement

**Out of scope:** Cloud deployment, real hardware integration, production security hardening, SMS/push notification services.

---

## 2. Test Objectives

1. Verify that the ML model loads and produces predictions without errors.
2. Verify that all API endpoints return correct responses for valid and invalid inputs.
3. Verify that the full alert flow (fall detected → countdown → cancelled/confirmed → caregiver notified → acknowledged) works end-to-end.
4. Verify that the elderly monitoring interface meets accessibility criteria (WCAG 2.2 AA).
5. Verify that the caregiver dashboard shows correct real-time status.
6. Verify that the Device Simulator correctly replays test-set windows and auto-navigates on fall detection.
7. Identify any usability problems before participant evaluation sessions.

---

## 3. Test Items

| Item | Version | Location |
|---|---|---|
| Logistic Regression pipeline | v1.0 | `fall_detection/models/fall_detection_pipeline.joblib` |
| Model metadata | v1.0 | `fall_detection/models/metadata.json` |
| FastAPI backend | v1.0 | `backend/` |
| Streamlit frontend | v1.0 | `frontend/` |
| SQLite database | — | `backend/fallguard.db` (created on first run) |
| Test dataset (cached) | SisFall Enhanced | `SisFall-Enhanced/Three Classes/x_test_3, y_test_3` |

---

## 4. Features to Be Tested

- Model loading at backend startup
- `POST /predict` and `POST /simulate` endpoints
- `GET /status` with correct countdown calculation and auto-escalation
- Incident state machine: DETECTED → COUNTDOWN → CANCELLED / CONFIRMED / ALERTED → ACKNOWLEDGED
- 409 conflict prevention during active countdown
- `GET /incidents` with limit parameter
- `POST /incidents/{id}/cancel`, `/confirm`, `/acknowledge` with note
- My Monitoring page: status banner, countdown, cancel button, emergency button, two-step confirmation
- Caregiver Dashboard: live KPIs, alert card, note input, acknowledge button, note echo
- Incident History: table, filters and incident outcomes
- Device Simulator: 30-step demo, auto-run at 0.5s, auto-navigate on fall
- About page: live metrics from `/model/info`
- Backend offline handling on all pages
- Text size and contrast (WCAG 2.2 AA)
- Status communicated by colour + icon + text

## 4b. Features Not Tested

- Real hardware wearable integration (not implemented)
- Live SMS and mobile push delivery in the browser test scope. FR-20 is evaluated as a mobile concept below.
- Multi-user accounts (not implemented)
- Production security (HTTPS, authentication, rate limiting)
- Performance under concurrent users (single-user prototype)

---

## 5. Test Approach

| Type | Approach | Tools |
|---|---|---|
| Functional | Manual test against acceptance criteria; some automated via pytest | pytest, browser |
| API | Direct HTTP calls via browser or curl | FastAPI Swagger UI (`/docs`), curl |
| Integration | End-to-end: simulator → alert → monitoring → caregiver → acknowledge | Browser (Chrome/Edge) |
| Usability | Think-aloud with 10–15 participants using task scenarios | Observation checklist, SUS |
| Accessibility | Manual browser checks + contrast ratio tool | Chrome DevTools, Colour Contrast Analyser |
| Regression | Re-run functional tests after any code change | Manual |

---

## 6. Test Environment

| Component | Specification |
|---|---|
| OS | Windows 11 (also tested on macOS Sonoma) |
| Python | 3.11+ |
| Streamlit | 1.67+ |
| FastAPI | 0.115+ |
| Browser | Chrome 120+ (primary), Edge 120+ (secondary) |
| Screen resolution | 1920×1080 (primary), 1366×768 (secondary) |
| Backend URL | http://localhost:8000 |
| Frontend URL | http://localhost:8501 |

---

## 7. Test Cases Summary

| TC ID | Type | Description | Priority | Requirement | Use Case | Status |
|---|---|---|---|---|---|---|
| TC-01 | Functional | Monitoring page loads and shows NORMAL banner | High | FR-01 | UC-01 | Pending |
| TC-02 | Functional | Status banner text is plain English with no jargon | High | NFR-03 | UC-01 | Pending |
| TC-03 | Functional | Battery percentage displayed on monitoring page | Medium | FR-03 | UC-01 | Pending |
| TC-04 | Functional | Battery percentage displayed on caregiver dashboard | Medium | FR-03 | UC-01 | Pending |
| TC-05 | Functional | Cancel alert within 10s returns status to NORMAL | High | FR-05 | UC-07 | Pending |
| TC-06 | Functional | Two-step confirmation shown before emergency alert | High | FR-06 | UC-08 | Pending |
| TC-07 | Functional | "Get Help Now" button visible during COUNTDOWN | High | FR-06 | UC-08 | Pending |
| TC-08 | Functional | Countdown auto-escalates to ALERTED after 10s | High | FR-07 | UC-11 | Pending |
| TC-09 | Functional | Caregiver dashboard shows live status (NORMAL) | High | FR-10 | UC-01 | Pending |
| TC-10 | Functional | Alert card appears on caregiver dashboard when ALERTED | High | FR-10 | UC-09 | Pending |
| TC-11 | Functional | Alert card shows incident status and timestamp | High | FR-11 | UC-10 | Pending |
| TC-12 | Functional | Acknowledge button updates incident to ACKNOWLEDGED | High | FR-12 | UC-10 | Pending |
| TC-13 | Functional | Note saved and echoed on acknowledge | Medium | FR-13, FR-14 | UC-10 | Pending |
| TC-14 | Functional | Incident History shows all recorded incidents | Medium | FR-15 | UC-12 | Pending |
| TC-15 | Functional | Incident History persists across page refreshes | Medium | FR-15 | UC-12 | Pending |
| TC-16 | Functional | Incident History status filter works correctly | Low | FR-16 | UC-12 | Pending |
| TC-17 | Functional | /simulate returns a demo classification and the resulting incident state | High | FR-02 | UC-05 | Pending |
| TC-18 | Functional | /simulate returns 409 during active countdown | High | FR-08 | UC-14 | Pending |
| TC-19 | Functional | Offline error message shown if backend unreachable | Medium | NFR-05 | UC-14 | Pending |
| TC-20 | Accessibility | Status banner heading ≥ 32px; body ≥ 16px | High | NFR-01 | UC-01 | Pending |
| TC-21 | Accessibility | Status communicated by colour + icon + text | High | NFR-02 | UC-01 | Pending |
| TC-22 | Functional | About page explains the simulation scope | Low | NFR-09 | — | Pending |
| TC-23 | Integration | Full flow: simulate → ALERTED → acknowledge in one session | High | All FR | All UC | Pending |
| TC-24 | Functional | Device Simulator auto-navigates to monitoring on fall | High | FR-17 | UC-05 | Pending |
| TC-25 | Functional | Model pipeline loads at startup without errors | High | FR-01 | — | Pending |

---

## 8. Pass/Fail Criteria

**Pass:** The feature behaves exactly as specified by the acceptance criteria for the linked user story and requirement.

**Fail:** Any deviation from the expected result, including:
- Incorrect status displayed
- UI element missing or non-functional
- Error message not shown when expected
- API returns wrong status code or body

**Partial:** Feature works in most cases but fails for a specific edge case. Document the edge case and severity.

---

## 9. Suspension Criteria

Testing will be suspended if:
- The backend fails to start (blocks all TC-01 to TC-25)
- The model file is missing or corrupt (blocks TC-17, TC-25)
- A critical bug is discovered that makes all subsequent tests invalid

Resume testing after the blocking issue is resolved.

---

## 10. Deliverables

| Deliverable | Location |
|---|---|
| Test plan (this document) | `09_Evaluation/Test_Plan.md` |
| Test cases detail | `09_Evaluation/Test_Cases.md` |
| Participant results template | `09_Evaluation/Participant_Results_Template.md` |
| Evaluation report (after sessions) | `09_Evaluation/Evaluation_Report_Template.md` |
| Defect log | Noted inline in Test Cases document under Actual Result column |

---

## 11. Schedule

| Phase | Activity | Target Sprint |
|---|---|---|
| Sprint 3 | Backend and ML functional tests | Sprint 3 |
| Sprint 4 | Frontend and integration tests | Sprint 4 |
| Sprint 4 | Accessibility tests | Sprint 4 |
| Sprint 4–5 | Usability evaluation with participants | Sprint 4–5 |
| Sprint 5 | Regression after any fixes | Sprint 5 |

## Verified functional checks

The 11 existing FastAPI tests passed using the supplied demo model and an isolated SQLite database. A Streamlit AppTest walkthrough used the real FastAPI routes and the isolated database. It rendered all five pages, replayed a demo input that opened the countdown, cancelled the first alert, acknowledged a second alert after simulated expiry, and displayed both incident outcomes in history. These checks are functional application evidence. The planned participant and accessibility checks retain their own evaluation status.

## Planned mobile notification checks

| Check | Activity | Expected observation |
|---|---|---|
| MN-01 | Present a mock phone notification while the caregiver is away from the dashboard | The caregiver recognises a possible-fall alert and can indicate how to open its incident. |
| MN-02 | In a later mobile build, let a staged alert expire while the caregiver view is closed | A notification arrives and opens the incident it refers to. |
| MN-03 | In a later mobile build, cancel a staged alert during the countdown | The incident is marked cancelled, and a phone notification is suppressed. |
