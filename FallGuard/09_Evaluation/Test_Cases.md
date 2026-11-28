# FallGuard — Test Cases

**Version:** 1.0  |  **Status:** Prepared; actual results pending execution

---

## Functional Tests

| TC ID | Req | Description | Preconditions | Steps | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|---|
| API-TC-01 | FR-02 | Load demo data | Dataset files present | Run `data_loader.load_dataset()` | Returns dict with correct shapes | — | Pending |
| API-TC-02 | FR-04 | Feature extraction | API-TC-01 passes | Extract features from 10 windows | Shape (10, 16); no NaN | — | Pending |
| API-TC-03 | FR-04 | Recreate demo artifact | API-TC-02 passes | Run `train.py` | Pipeline artifact can generate a demo output | — | Pending |
| API-TC-04 | FR-04 | Export demo artifact | API-TC-03 passes | Check `models/` directory | `.joblib` and `metadata.json` exist | — | Pending |
| API-TC-05 | FR-04 | POST /predict — non-fall window | Backend running; model loaded | POST 512 non-fall values | `predicted_class: "non_fall"` | — | Pending |
| API-TC-06 | FR-04 | POST /predict — fall window | Backend running; model loaded | POST 512 fall-like values | `predicted_class: "fall"` | — | Pending |
| API-TC-07 | FR-04 | POST /predict — wrong length | Backend running | POST 300 values | HTTP 422 error | — | Pending |
| API-TC-08 | FR-02 | POST /simulate — valid index | Backend running | POST `{"window_index": 0}` | Returns prediction; incident created if fall | — | Pending |
| API-TC-09 | FR-02 | POST /simulate — invalid index | Backend running | POST `{"window_index": 99999}` | HTTP 422 error | — | Pending |
| API-TC-10 | FR-15 | Incidents persist | API-TC-08 created incident | Restart backend; GET /incidents | Incident still present | — | Pending |
| API-TC-11 | FR-12 | Acknowledge incident | Active ALERTED incident exists | POST /incidents/{id}/acknowledge | Status = ACKNOWLEDGED | — | Pending |
| API-TC-12 | FR-05 | Cancel incident | Active DETECTED incident exists | POST /incidents/{id}/cancel | Status = CANCELLED; is_false_alarm = true | — | Pending |
| API-TC-13 | FR-05 | Cancel already-acknowledged | ACKNOWLEDGED incident | POST /incidents/{id}/cancel | HTTP 422: cannot cancel in this state | — | Pending |
| API-TC-14 | FR-06 | Confirm incident | Active DETECTED incident | POST /incidents/{id}/confirm | Status = ALERTED | — | Pending |
| API-TC-15 | FR-19 | Health endpoint | Backend running | GET /health | `{"status": "ok"}` | — | Pending |
| API-TC-16 | FR-18 | Model info endpoint | Model loaded | GET /model/info | Returns metadata with n_features, version | — | Pending |

---

## Usability Tasks (from HTA)

| UT ID | Persona | Task | From HTA | Success Criterion |
|---|---|---|---|---|
| UT-01 | Margaret | Identify current monitoring status | HTA 1 | Correct identification in < 10 s |
| UT-02 | Margaret | Cancel a false alarm | HTA To-Be 3 | Completed in ≤ 2 taps |
| UT-03 | Margaret | Confirm an emergency | HTA To-Be 4 | Completed in ≤ 2 taps |
| UT-04 | David | Find a new active alert | HTA Caregiver 1 | Located in < 15 s |
| UT-05 | David | Acknowledge an alert | HTA Caregiver 2 | Completed in ≤ 2 taps |
| UT-06 | David | Find a previous incident | HTA Caregiver 3 | Located in < 30 s |
| UT-07 | David | Check simulated battery | HTA Caregiver 4 | Located in < 10 s |

---

## SUS Questionnaire (Standard 10-item scale)

Administered after usability tasks. Score calculated per standard SUS formula.
Target: ≥ 70 for each user group.

---

## Accessibility Checks

| Check | Standard | Method | Status |
|---|---|---|---|
| Body text contrast | WCAG 2.2 AA (4.5:1) | Browser devtools contrast checker | Pending |
| Large text contrast | WCAG 2.2 AA (3:1) | Browser devtools | Pending |
| Touch target size | 48×48 px minimum | Inspect element measurements | Pending |
| Non-colour status | WCAG 1.4.1 | Visual inspection without colour | Pending |
| Keyboard navigation | WCAG 2.1.1 | Tab through interface | Pending |
| Screen reader labels | WCAG 4.1.2 | axe DevTools scan | Pending |
