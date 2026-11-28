# FallGuard — Software Requirements Specification

**Edition:** 28 November 2026

---

## 1. Introduction

FallGuard is a simulation-based fall detection prototype for an elderly user and their
family caregiver. It uses the SisFall Enhanced dataset and a Logistic Regression
classifier to demonstrate a wearable-to-dashboard monitoring flow.

---

## 2. Terminology

| Term | Definition |
|---|---|
| Fall | A possible-fall event generated in the demonstration |
| Non-fall | A replay input that does not trigger an alert |
| Incident | A database record created when a fall is detected |
| Countdown | 10-second demo window for the elderly user to cancel a false alarm |
| Acknowledge | Caregiver action confirming they have received an alert |
| Window | A 512-value segment consumed by the legacy demo adapter |

---

## 3. Functional Requirements

| ID | Requirement | Priority | Acceptance criteria |
| --- | --- | --- | --- |
| FR-01 | Show current monitoring status | Must | The browser displays normal, countdown or alerted status |
| FR-02 | Replay SisFall-derived demo inputs | Must | Step submits a replay input and shows whether an alert was created |
| FR-03 | Show simulated device battery | Should | Monitoring and caregiver views show a battery percentage labeled as simulated |
| FR-04 | Start the possible-fall workflow | Must | The existing demo classifier can trigger a stored incident and countdown |
| FR-05 | Cancel a false alarm | Must | During the 10-second demo countdown use I’m OK to return to normal |
| FR-06 | Confirm a browser-demo emergency | Must | Desktop user confirms in two steps and the incident changes to ALERTED |
| FR-07 | Escalate on expiry | Must | The backend computes expiry and a status request exposes the alert |
| FR-08 | Prevent duplicate alerts during a countdown | Must | POST /simulate rejects a new replay while a countdown is pending |
| FR-09 | Log processed simulator inputs | Should | The simulator records input, demo classification and whether an alert was created |
| FR-10 | Show current status and active alerts to caregivers | Must | Caregiver status refreshes and the alert card is prominent |
| FR-11 | Show incident context | Must | Alert card shows the event time, incident status and simulated battery |
| FR-12 | Acknowledge an alert | Must | Acknowledgement updates status to ACKNOWLEDGED |
| FR-13 | Accept an optional caregiver note | Should | A note submitted with acknowledgement appears in history |
| FR-14 | Confirm that an action completed | Must | Acknowledgement displays confirmation and echoes any saved note |
| FR-15 | Store and display incident history | Must | SQLite retains event records across browser sessions |
| FR-16 | Filter incident history | Could | Filter by status and cancellation flag |
| FR-17 | Open the monitoring page when replay triggers an alert | Should | Step or auto-run opens the countdown after incident creation |
| FR-18 | Explain the model’s role in the simulation | Should | About and /model/info describe the unvalidated demo component |
| FR-19 | Expose a health check | Must | GET /health returns an ok status |
| FR-20 | Notify the caregiver on mobile when an alert escalates | Must for mobile design | Show a phone notification for each escalated incident, including when the caregiver view is closed. Suppress the notification if the wearer cancels before escalation. Tapping opens the relevant alert. |

---

## 4. Non-Functional Requirements

| ID | Requirement | Check |
| --- | --- | --- |
| NFR-01 | Large readable text and controls | Inspect monitoring headings, labels and targets |
| NFR-02 | Colour-independent status | Use text and an icon in addition to colour where state would otherwise be ambiguous |
| NFR-03 | Plain language | Use concise action labels and state descriptions |
| NFR-04 | Contrast and input accessibility | Use WCAG guidance to check contrast, scaling and keyboard access |
| NFR-05 | Offline feedback | Display a clear error when the backend is unavailable |
| NFR-06 | Consistent feedback | Show the result after each user action |
| NFR-07 | Local privacy scope | Run the academic prototype locally with illustrative personas |
| NFR-08 | Reproducible demo | Keep the replay inputs and trigger artifact stable for demonstrations |
| NFR-09 | Transparent simulation scope | Explain which device behaviour is simulated and the limits of the demo classifier |
| NFR-10 | Separate evaluation methods | Record functional checks and design inspection separately from participant evidence |
| NFR-11 | Observable alert timing | Record incident creation, escalation, transport receipt and screen opening separately. Report desktop polling and future phone delivery latency separately. |
| NFR-12 | Private mobile notification content | Keep the lock-screen message generic and show incident details only in the authorised caregiver view. |

---

## 5. MoSCoW prioritisation

Must, Should and Could priorities apply to the stated implementation or design context. A local Must is a core browser requirement. A mobile Must is a core requirement for the intended phone workflow. Mobile push is a core requirement for the intended caregiver experience. Live delivery, physical hardware, and model validation are outside the scope of the local browser demo.

---

## 6. Use Cases

| ID | Scenario | Actor |
| --- | --- | --- |
| UC-01 | View monitoring or device status | Wearer / Caregiver |
| UC-02 | Open the caregiver dashboard | Caregiver |
| UC-03 | Open the simulator | Demo operator |
| UC-04 | Start replay | Demo operator |
| UC-05 | Process demo input and show a possible fall | System |
| UC-06 | Display the pending countdown | System |
| UC-07 | Cancel a false alarm | Wearer |
| UC-08 | Confirm the emergency in the browser | Wearer |
| UC-09 | Read the simulated caregiver alert | Caregiver |
| UC-10 | Review and acknowledge the alert | Caregiver |
| UC-11 | Escalate after countdown expiry | System |
| UC-12 | Review incident history | Caregiver |
| UC-13 | View simulation information | Demo operator |
| UC-14 | Handle duplicate input or service failure | System |
| UC-15 | Receive a mobile notification and open its active incident | Caregiver |

---

## 7. User Stories

The [User Stories](User_Stories.md) document records scenarios for Margaret and David, priorities and test links. The [traceability matrix](../08_Implementation/Traceability_Matrix.md) connects the research assumptions, design and implementation.

---

## Wearable and mobile concept scope

The watch concept has two screens: a normal time display and a possible-fall alert. The watch vibrates at alert onset and displays a 10-second demo countdown. A single physical side-button press during the countdown cancels the alert and returns the wearer to the clock. When the timer expires, the intended mobile flow sends the caregiver a phone notification. Tapping it opens the incident in the mobile caregiver view, which places the active alert and acknowledgement before device status and recent incidents.

Watch acceptance checks cover readable alert text and countdown, vibration represented as an onset cue, a single side-button press during the countdown, and a visible return to the clock. Inspect the visible cues and actions in the static Figma storyboard. The Streamlit demo supports functional checks for cancellation, expiry and acknowledgement. Clickable Figma transitions are pending. The FR-20 delivery and notification-tap checks require a later mobile implementation.

## Use-case coverage

| Use case | Story | Evidence or planned check |
|---|---|---|
| UC-01 | US-01, US-08, US-15, US-16 | DC-01 and DC-02 |
| UC-02 | US-16 | DC-02 |
| UC-03 | US-22 | DC-03 |
| UC-04 | US-22 | DC-03 |
| UC-05 | US-02, US-22 | DC-03 |
| UC-06 | US-03 | DC-04 |
| UC-07 | US-03 | DC-05 and DC-14 |
| UC-08 | US-04, US-07 | DC-11 and planned D-W3 participant task |
| UC-09 | US-09 | DC-06 |
| UC-10 | US-10, US-11, US-12 | DC-07 |
| UC-11 | US-17 | DC-06 and DC-14 |
| UC-12 | US-13, US-14 | DC-08, DC-10 and DC-13 |
| UC-13 | US-23 | DC-09 |
| UC-14 | US-18, US-19 | DC-04, DC-12 and DC-15 |
| UC-15 | US-21 | MN-01 to MN-03, planned |
