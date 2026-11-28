# FallGuard — Functional test results

**Execution date:** 28 November 2026

## Test environment and evidence

The desktop checks used Windows, Python 3.12.9, Streamlit 1.67.0, FastAPI 0.163.1, SQLAlchemy 2.1.8 and pytest 9.2.0. AppTest drove the real Streamlit page code against a FastAPI test client backed by a temporary SQLite file. No personal or production data was used. The existing pytest suite reported **11 passed**.

The audit exercised 15 targeted checks. Fourteen matched the expected behaviour. DC-14 exposed a deadline edge case. The test for expiry set the incident timestamp beyond the demo interval and then polled status.

| Case | Observed result |
|---|---|
| DC-01 | Monitoring opened with NORMAL state. |
| DC-02 | Caregiver Dashboard rendered its device metrics and the default simulated battery was 85%. |
| DC-03 | The simulator returned 30 inputs. A replay opened the countdown and created DETECTED. |
| DC-04 | The status endpoint returned COUNTDOWN. Duplicate replay returned HTTP 409. |
| DC-05 | Browser cancellation recorded CANCELLED and returned to NORMAL. |
| DC-06 | The first status poll after a simulated expiry returned ALERTED and the caregiver action was visible. |
| DC-07 | Caregiver acknowledgement and the entered note were saved. |
| DC-08 | History showed both the cancelled and acknowledged incidents. |
| DC-09 | About explained that the classifier is unvalidated. |
| DC-10 | The false-alarm filter displayed only the cancelled record. |
| DC-11 | Premature acknowledgement returned HTTP 422. API confirmation recorded the timestamp and set ALERTED. |
| DC-12 | Invalid sensor-vector length and out-of-range replay each returned HTTP 422. |
| DC-13 | Acknowledgement and its note persisted after reopening the same SQLite file. |
| DC-14 | A direct cancellation after expiry but before the first status poll returned HTTP 200 and recorded CANCELLED. The expected behaviour was to reject the late cancellation. |
| DC-15 | Simulated connection failure displayed the service-unavailable message on the caregiver page. |

## Regression and later evaluation

Enforce the deadline on cancellation and process escalation independently of UI polling. Re-test requests before, at and after expiry, and verify that a cancelled incident suppresses phone delivery. The desktop exercise supports functional claims. Participant task metrics, SUS, physical-device detection accuracy, false-alarm rates and live alert latency require the planned studies and hardware/mobile build.
