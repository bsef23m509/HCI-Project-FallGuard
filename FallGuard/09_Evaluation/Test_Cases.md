# FallGuard — Desktop functional test cases

Use the temporary SQLite database and the existing replay assets. For observed outcomes see Test Results. Planned mobile, hardware, accessibility and participant checks are in the Test Plan and Evaluation Plan.

| Case | Use case | Action | Expected behaviour |
|---|---|---|---|
| DC-01 | UC-01 | Open My Monitoring | Show normal status with no unresolved incident. |
| DC-02 | UC-01, UC-02 | Open Caregiver Dashboard and read device status | Dashboard renders; simulate device battery. |
| DC-03 | UC-03–UC-05 | Load the 30-step replay and advance until an event | Replay creates a DETECTED incident and opens monitoring. |
| DC-04 | UC-06, UC-14 | Inspect the countdown and replay again while it is active | Expose COUNTDOWN and reject duplicate replay with HTTP 409. |
| DC-05 | UC-07 | Select I’m OK while countdown is active | Record CANCELLED and return to normal. |
| DC-06 | UC-09, UC-11 | Age an incident past the interval and poll status | Expose ALERTED and show caregiver acknowledgement action. |
| DC-07 | UC-10 | Enter a note and acknowledge an active alert | Record ACKNOWLEDGED and the note. |
| DC-08 | UC-12 | Open Incident History | Show cancelled and acknowledged outcomes. |
| DC-09 | UC-13 | Open About | Explain replay, simulation scope and unvalidated classifier. |
| DC-10 | UC-12 | Filter for false alarms | Only the cancelled record remains visible. |
| DC-11 | UC-08, UC-10 | Try premature acknowledgement and then confirm a pending incident via API | Reject premature acknowledgement; confirmation writes ALERTED and the confirmation time. |
| DC-12 | UC-14 | Submit invalid sensor-vector length and out-of-range replay | Return HTTP 422 for both requests. |
| DC-13 | UC-12 | Reopen the same SQLite file and request the saved incident | Acknowledgement and caregiver note persist. |
| DC-14 | UC-07, UC-11 | Send a direct cancellation after expiry and before status polling | Reject the late request and preserve escalation. |
| DC-15 | UC-14 | Simulate a backend connection failure and open Caregiver Dashboard | Display service-unavailable feedback. |
