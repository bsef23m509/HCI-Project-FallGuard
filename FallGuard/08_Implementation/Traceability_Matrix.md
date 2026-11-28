# FallGuard — HCI-to-Implementation Traceability Matrix

**Document:** TRACE-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Date:** November 2026  
**Purpose:** Connects every major design decision from raw research insight through to implemented code and test cases. Ensures the implementation is justified by user needs, not arbitrary decisions.

---

## How to Read This Matrix

Each row traces one user need from left to right:

> **Design Assumption** → **Empathy Map** → **Persona Need** → **Pain Point** → **HTA Task** → **User Story** → **Requirement** → **Use Case** → **To-Be Task** → **User Flow** → **STN State** → **Wireframe** → **Implemented Feature** → **Test Case**

---

## Traceability Table

| # | Design Assumption | Empathy Map Insight | Persona Need | As-Is Pain Point | HTA Task | User Story | Requirement | Use Case | To-Be Task | User Flow | STN State | Wireframe | Implemented Feature | Test Case |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Elderly users fear a long wait for help after a fall | Feels helpless when alone; Gains: quick response | Margaret needs fall detection without manual activation | As-Is: Must self-initiate help call; delays when injured | HTA-M-2.0: Seek assistance after suspected fall | US-01, US-04 | FR-04: Start the possible-fall workflow | UC-05: Detect potential fall | To-Be HTA-M-2.0: System detects and alerts | UF-04: Potential fall detected | DETECTED state | Screen 2 (Countdown banner) | `backend/api/routes.py POST /simulate` creates Incident on fall prediction | TC-17, TC-08 |
| 2 | False alarm anxiety — users fear worrying family unnecessarily | Says: "I hate it when it goes off for nothing"; Pains: embarrassment | Margaret needs to cancel a false alarm easily | As-Is: Medical alert pendants often hard to cancel | HTA-M-2.2: Cancel false alarm | US-03 | FR-05: User can cancel within countdown window | UC-07: Cancel false alarm | To-Be: single-click cancel within 10s | UF-06: False alarm cancellation | COUNTDOWN → CANCELLED | Screen 2 (I'm OK button), Screen 1 (after cancel) | `monitoring.py POST /incidents/{id}/cancel` via "I'm OK" button | TC-05 |
| 3 | Users can accidentally trigger emergency buttons | Thinks: "What if I press it by mistake?"; Pains: anxiety about errors | Margaret needs confirmation before emergency alert is sent | As-Is: Pendant buttons often single-press | HTA-M-2.3: Confirm emergency | US-07, US-04 | FR-06: Emergency confirmation requires two steps | UC-08: Confirm emergency | To-Be: two-step confirmation dialog | UF-07: Emergency confirmation | COUNTDOWN → CONFIRMED → ALERTED | Screen 4 (two-step dialog) | `monitoring.py` two-step confirm: `help_confirm_pending` session state + confirm button | TC-06 |
| 4 | Countdown must expire automatically if user is incapacitated | Feels: terrified if unable to reach device; Gains: automatic escalation | Margaret needs system to call for help even if she cannot | As-Is: No automatic escalation; must self-call | HTA-M-2.4: Countdown expiry | US-17 | FR-07: Auto-escalate after 10s with no action | UC-11: Handle no user response | To-Be: server-side timeout | UF-08: Countdown expiration | DETECTED → ALERTED (auto) | Screen 3 (ALERTED banner) | `routes.py _compute_status()` auto-escalates when `age >= COUNTDOWN_SEC` | TC-08 |
| 5 | Large text and high contrast required for elderly users | Does: squints at small text, moves closer to screen; Pains: eye strain | Margaret needs readable interface without strain | As-Is: Generic health apps use small text | HTA-M-1.1: View current status | US-05, US-06 | NFR-01: Large readable text and controls | UC-01: View monitoring status | To-Be: large accessible status banner | UF-01: Open monitoring interface | NORMAL state | Screen 1 (green banner, 38px H1) | `monitoring.py st.html()` custom CSS: h1 2.4rem, btn min-height 56px | TC-20 |
| 6 | Caregivers need immediate visibility of an active alert | Says: "I need to see it the moment something happens"; Gains: peace of mind | David needs prominent alerts on the dashboard | As-Is: Checks phone sporadically; could miss alerts | HTA-D-2.1: Spot new alert | US-09, US-16 | FR-10: Dashboard shows active alerts prominently | UC-09: Receive caregiver alert notification | To-Be: dashboard fragment refreshes every 5s | UF-10: Caregiver notification | ALERTED state (caregiver) | Screen 6 (alert card) | `caregiver.py @st.fragment(run_every=5)` + alert card with red border | TC-10 |
| 7 | Caregivers need alert details to assess severity | Says: "I need to know if it's serious"; Pains: wasted trips for false alarms | David needs fall probability and timestamp to judge urgency | As-Is: Phone call with no detail | HTA-D-2.2: Review alert details | US-10 | FR-11: Alert card shows probability, timestamp, battery | UC-10: Acknowledge alert | To-Be: structured alert card with KPIs | UF-10 | ALERTED state | Screen 6 (alert card body) | `caregiver.py` alert card: `fall_prob`, `ts`, `battery` in caption | TC-11 |
| 8 | Caregivers want to record what action they took | Says: "I want to remember what I did"; Pains: memory fails over multiple incidents | David needs a note field when acknowledging | As-Is: Relies on personal memory or text message | HTA-D-2.3: Acknowledge incident | US-12 | FR-13: Acknowledge includes optional note | UC-10 | To-Be: note input on acknowledge | UF-10 | ALERTED → ACKNOWLEDGED | Screen 6 (note input), Screen 7 (note echoed) | `caregiver.py` `st.text_input` note + `api_post(/acknowledge, {caregiver_note})` | TC-13 |
| 9 | Caregiver note should be visible after submission | Thinks: "Did it save my note?"; Pains: uncertainty after action | David needs confirmation the note was saved | As-Is: No confirmation in existing tools | HTA-D-2.3: Confirm acknowledgement | US-12 | FR-14: Post-acknowledge shows saved note | UC-10 | To-Be: success message echoes note | UF-10 | ACKNOWLEDGED state | Screen 7 (success + note text) | `caregiver.py` success message: `msg += f'\nNote saved: *"{saved_note}"*'` | TC-13 |
| 10 | Caregivers need incident history for pattern review | Says: "I want to look back over the past week"; Gains: informed GP conversations | David needs a filterable history of all incidents | As-Is: No persistent record; relies on memory | HTA-D-3.1: Review history | US-13, US-14 | FR-15 and FR-16: Incident history and filters | UC-12: View incident history | To-Be: filterable sortable table | UF-11: Incident history | (not an alert state) | Screen 8 (history table) | `history.py` + `GET /incidents?limit=200` + status/FA filters | TC-15, TC-16 |
| 11 | Users need to know the device is working | Feels: anxious when unsure device is active; Pains: uncertainty | Both personas need clear device-active indicator | As-Is: Pendant has only an LED (not visible from across room) | HTA-M-1.2 / HTA-D-1.2: Check device status | US-08, US-15 | FR-03: Display monitoring status and simulated battery | UC-01 | To-Be: persistent metric cards | UF-01 | NORMAL state | Screens 1, 5 (metric cards) | Monitoring + caregiver pages: battery metric from `GET /status` or `GET /device` | TC-03, TC-04 |
| 12 | App must not be unusable when server is down | Pains: confusion if screen goes blank; Pains: silent failure | Both personas need a clear offline message | As-Is: No fallback in current tools | — | US-19 | NFR-05: Display offline error message | UC-14: Handle connectivity failure | To-Be: health check on page load | UF-12: Sensor/connectivity failure | (error state) | Screens 1, 5, 9 (error message) | `_api.py backend_alive()` → `st.error()` with restart instructions if unreachable | TC-19 |
| 13 | Duplicate alerts during rapid sensor readings cause confusion | Thinks: "Why are there 5 alerts in one minute?"; Pains: alert fatigue | Both personas need clean, non-duplicate alert flow | As-Is: Pendant can fire multiple times | — | US-18 | FR-08: Prevent duplicate incidents during active countdown | UC-14 | To-Be: 409 conflict prevention | — | DETECTED (active, blocks new) | Screen 9 (auto-run disabled during alert) | `routes.py POST /simulate` returns HTTP 409 if DETECTED incident within countdown | TC-18 |
| 14 | The prototype must explain its simulation scope | — | — | — | — | — | NFR-09: Prominent model limitation disclaimer | — | — | — | — | Screen 10 (About and simulation scope) | `about.py` explains the role of the demo classifier and the simulated device | TC-22 |
| 15 | Status must communicate to colour-blind users | Pains: colour blindness affects ~8% of males; Pains: missed alerts | Both personas need non-colour status communication | As-Is: Some alarms use colour-only LEDs | HTA-M-1.1 | US-05, US-06 | NFR-02: Colour + icon + text always combined (WCAG 1.4.1) | UC-01 | To-Be: icon + text in every status | — | All states | All screens (icon always with text) | Every status banner uses emoji/icon AND text. `INCIDENT_STATUS_ICON` dict in `_api.py` | TC-21 |

---

## Coverage Summary

| Feature Area | Stories Covered | Requirements | Use Cases | Test Cases |
|---|---|---|---|---|
| Elderly monitoring interface | US-01 to US-08 | FR-01 to FR-08, NFR-01, NFR-02 | UC-01, UC-05 to UC-09, UC-11 | TC-01 to TC-08, TC-20, TC-21 |
| Caregiver dashboard | US-09 to US-16 | FR-09 to FR-15 | UC-09, UC-10, UC-12 | TC-09 to TC-16 |
| System reliability | US-17 to US-20 | FR-07, FR-08, NFR-05 | UC-11, UC-14 | TC-08, TC-18, TC-19 |
| Accessibility | US-05, US-06, US-20 | NFR-01, NFR-02 | UC-01 | TC-20, TC-21 |
| Model transparency | — | NFR-09 | — | TC-22 |

---

## Document Cross-References

| Document | Location |
|---|---|
| User Stories | `04_Requirements_and_To_Be_Design/User_Stories.md` |
| Requirements Document | `04_Requirements_and_To_Be_Design/Requirements_Document.md` |
| As-Is HTAs | `03_Task_Analysis/As_Is_HTA/` |
| To-Be HTAs | `03_Task_Analysis/To_Be_HTA/` |
| User Flows | `05_Interaction_Design/User_Flows/` |
| STNs | `05_Interaction_Design/STNs/` |
| Low-Fi Wireframes | `06_Prototypes/Low_Fidelity/Wireframes_LowFi.md` |
| Test Cases | `09_Evaluation/Test_Cases.md` |

## Concept interaction checks

| Scenario | Interface | Observable result |
|---|---|---|
| Falsely triggered alert | Watch | Vibration is represented at onset. Pressing the side button before expiry returns to the clock. |
| Wearer takes no action | Watch and mobile caregiver | The storyboard shows the intended alert after expiry. The desktop demo verifies the state change. |
| Caregiver receives the alert away from a desk (FR-20, UC-15) | Mobile notification and caregiver view | In a concept walkthrough, present a mock notification and verify that the caregiver can identify the intended incident and locate acknowledgement. Verify closed-view delivery and incident linking on a later mobile build. |
| Wearer cancels before escalation (FR-05, FR-20) | Watch and mobile notification | The browser demo verifies cancellation. The mobile design suppresses a notification for a cancelled incident. Verify suppression when live delivery is implemented. |
