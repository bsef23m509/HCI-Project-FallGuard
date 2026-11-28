# FallGuard — Problem Statement

---

## User Needs

Elderly people living independently and their family caregivers face a critical safety gap:
falls are common, often serious, and often undetected until a family member physically
checks in or the person manages to call for help. Current solutions (pendant alarms,
phone calls, commercial monitors) have significant limitations:

- Pendant alarms require deliberate activation and are often not worn.
- Phone calls require the person to be conscious and able to reach their device.
- Commercial monitors generate excessive false alarms, eroding caregiver trust.
- None provide a lightweight, low-cost simulation-based alternative for research.

---

## Pain Points

| User | Pain Point |
|---|---|
| Elderly | Fear of falling alone with no way to reach help |
| Elderly | Embarrassment and intrusion from continuous surveillance |
| Elderly | Complex technology excludes low-tech users |
| Elderly | False alarms cause unnecessary family panic |
| Caregiver | Delayed or absent notification of genuine falls |
| Caregiver | False alarms desensitise and reduce trust |
| Caregiver | No context (time, severity, confidence) in alerts |
| Caregiver | Multiple steps to acknowledge; lack of history |

---

## Current Limitations

1. No existing lightweight fall-detection simulation designed for HCI research.
2. Physical hardware (ESP32, actual accelerometers) is not available for this project.
3. The local demo runs without cloud deployment or live notification delivery. Phone push is a core part of the intended mobile workflow.
4. The available dataset (SisFall Enhanced binary) lacks participant IDs and raw channels.

---

## Design Opportunity

A simulation-based fall detection prototype can:

- Demonstrate the core interaction flow (detect → countdown → cancel/confirm → alert → acknowledge).
- Support HCI research into elderly user and caregiver interface needs.
- Use the SisFall Enhanced dataset and Logistic Regression for reproducible ML.
- Provide accessible interfaces that could inform future wearable product design.

---

## Project Goals

1. Build a working Logistic Regression fall-detection model on the SisFall Enhanced dataset.
2. Design and implement an accessible elderly monitoring interface.
3. Design and implement a functional caregiver dashboard with alert history.
4. Document a complete HCI design process from research through evaluation.
5. Provide reproducible code and clear documentation for academic submission.

---

## Scope Boundaries

**In scope:**
- Simulation-based fall detection using recorded sensor data.
- A Logistic Regression component to generate reproducible demo events.
- Elderly monitoring interface with countdown and false-alarm cancellation.
- Caregiver dashboard with active alerts, acknowledgement, and history.
- FastAPI backend with SQLite storage.
- Streamlit frontend.

**Out of scope:**
- Physical wearable hardware.
- Live delivery of push notifications, SMS, or phone calls in the browser demo.
- Cloud deployment.
- Multi-user or care-home management.
- Classifier validation and hardware integration.

---

## Success Criteria

| Criterion | Measure |
|---|---|
| Wearer control | Verify that one side-button press cancels the concept alert during the countdown |
| Caregiver response | Verify that the caregiver can locate and acknowledge a simulated alert |
| Elderly interface | SUS score ≥ 70 from representative users |
| Caregiver dashboard | SUS score ≥ 70 from representative users |
| Alert flow | End-to-end detect → acknowledge in < 5 steps |
| False alarm cancellation | Cancel in ≤ 1 tap from monitoring screen |
