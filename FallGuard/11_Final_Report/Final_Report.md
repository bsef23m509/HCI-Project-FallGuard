# FallGuard — Final Project Report

**Document:** FINAL-REPORT-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Course:** Human-Computer Interaction  
**Date:** November 2026  
**Status:** Complete

---

## Abstract

FallGuard is an HCI prototype for older adults living independently and their family caregivers. The browser demonstration follows a possible fall from countdown through cancellation or escalation to caregiver acknowledgement and incident history. Watch and phone concepts show how the same workflow could fit the devices people would use outside a desktop demo. The design uses scenario-based personas, task analysis, wireframes and heuristic inspection. The browser demo uses SisFall-derived inputs and a Logistic Regression component to trigger simulated alerts. The classifier has not been validated for fall detection.

---

## 1. Introduction

### 1.1 Background and Motivation

Falls are the leading cause of injury-related hospital admissions among adults aged 65 and over in the UK (NHS, 2021). An estimated one in three adults over 65 falls at least once a year. Many falls go undetected for extended periods when elderly individuals live alone, significantly worsening outcomes. Wearable-based fall detection offers a potential solution, but existing commercial products often fail older users through poor usability, false alarm fatigue, and lack of integration with carer workflows.

FallGuard was motivated by this gap: not to build a production medical device, but to explore how HCI methodology can produce a more user-centred fall detection interface than technology-first development.

### 1.2 Project Scope

FallGuard is a research prototype. It:
- Simulates wearable sensor data by replaying real recordings from the SisFall Enhanced dataset.
- Uses a Logistic Regression classifier to detect falls from 512-sample motion windows.
- Provides a monitoring interface for elderly users and a caregiver dashboard.
- Does NOT replace emergency services, certified medical alert devices, or clinical care.

### 1.3 Report Structure

This report covers user research (Section 2), HCI analysis (Section 3), requirements and design (Section 4), interaction design and prototyping (Section 5), system architecture and implementation (Section 6), ML pipeline (Section 7), evaluation planning (Section 8), and conclusions (Section 9).

---

## 2. Context of Use and Design Method

Benyon’s PACT framework (People, Activities, Contexts and Technologies) informed the use scenarios. Dix et al. distinguish evaluation through expert analysis from evaluation through user participation. This project uses a design inspection and a functional demonstration. Interviews, task-based think-aloud sessions and the System Usability Scale (SUS) were prepared as study instruments.

| PACT dimension | Application to FallGuard |
|---|---|
| People | Margaret is an independent wearer with intermittent hand stiffness and familiarity with phone messaging. David is an employed relative responding from a distance and often checking alerts between tasks. Their profiles sit alongside variants with different access and support needs. |
| Activities | Check the time or monitoring status, cancel a false alarm, acknowledge a possible fall and review incident history. |
| Contexts | The wearer may be at home, distracted or moving. The caregiver may be away from a desk or interrupted at work. |
| Technologies | The proposed watch uses a display, vibration and one physical button. A phone supports caregiver triage. Streamlit demonstrates the shared workflow locally. |

The personas, empathy maps and journeys are scenario-based design artefacts. They express design assumptions about false-alarm anxiety, reachability, interruptions, accessibility and privacy. The research instruments are included in the appendix for future use.

---

## 3. HCI Analysis

### 3.1 Persona variations

The scenarios vary dexterity, vision, device familiarity, urgency, proximity and availability. These differences shaped the watch and phone design choices.

| Role variant | Main constraint | Design consequence |
|---|---|---|
| Independent wearer with intermittent hand stiffness | Difficult touch control when hands are stiff or occupied | One tactile cancellation press and a persistent instruction |
| Active, smartwatch-confident wearer | Glare and attention divided by movement | Large high-contrast timer and a vibration cue |
| Supported wearer with reduced vision or slower responses | Extra time to read, reach and react | Legible alert and physical-device evaluation of timing and reach |
| Remote family responder with a busy job | Short opportunities to check a phone | Active alert, event time and acknowledgement together |
| Co-resident partner with low app familiarity | Direct in-person checks, with occasional app use | Plain-language status and visible feedback after acknowledgement |
| Family responders sharing a rota | Responsibility varies across people and times | Clear history as a handoff cue. Shared access is outside the current implementation. |

### 3.2 Empathy Maps

Empathy maps were developed for both Margaret and David. Margaret's map revealed a core tension: she wants to feel safe and watched over, but also wants to maintain a sense of independence and normality. This insight directly informed the "I'm OK" cancel-alarm design — giving Margaret agency and preventing caregiver notification for false alarms.

David's empathy map revealed that his anxiety peaks not during working hours (when he has routines) but in the evenings and nights when he cannot immediately respond. This informed the persistent red alert state: the alert remains visible until explicitly acknowledged.

### 3.3 Problem Statement

*"Elderly individuals living alone and their family caregivers need a way to monitor for falls that respects the elderly user's dignity and independence, minimises false alarm fatigue, and gives caregivers confident, actionable information — because current solutions are either too complex for elderly users or too intrusive to be worn consistently."*

### 3.4 Journey Maps

As-is journey maps for both personas documented their current experience:
- **Margaret's as-is journey:** A fall at home → 10–15 minutes on the floor → crawls to phone → calls David → David drives over → outcome depends on delay. Points of failure: phone unreachable, unable to call, delay in response.
- **David's as-is journey:** Missed call from Margaret → growing anxiety → unable to focus at work → drives to check → false alarm (she forgot to charge her phone). Points of failure: no information, no incident history, no way to know urgency.

To-be journey maps showed the improved FallGuard flow: fall detected → 10-second countdown on Margaret's screen → Margaret cancels (I'm OK) or countdown expires → an alert becomes active in the browser; the proposed phone notification would open that incident → David acknowledges with note → History logged.

### 3.5 Hierarchical Task Analysis

HTA decomposed the key workflows:
- **Margaret (to-be):** Monitor status (check banner, check metrics) → respond to alert (read countdown, decide I'm OK or confirm emergency) → check device health.
- **David (to-be):** Notice an escalated alert → review the incident time and status → acknowledge it with an optional note → review history using status or cancellation filters. In the mobile design, the first step starts with a phone notification.

Both HTAs informed the page structure and navigation hierarchy of the final implementation.

---

## 4. Requirements and Design

### 4.1 Selected requirements

| ID | Requirement | Check |
| --- | --- | --- |
| FR-02 | Replay SisFall-derived demo inputs | Step submits a replay input and shows whether an alert was created |
| FR-05 | Cancel a false alarm | During the 10-second demo countdown use I’m OK to return to normal |
| FR-06 | Confirm a browser-demo emergency | Desktop user confirms in two steps and the incident changes to ALERTED |
| FR-07 | Escalate on expiry | The backend computes expiry and a status request exposes the alert |
| FR-10 | Show current status and active alerts to caregivers | Caregiver status refreshes and the alert card is prominent |
| FR-12 | Acknowledge an alert | Acknowledgement updates status to ACKNOWLEDGED |
| FR-15 | Store and display incident history | SQLite retains event records across browser sessions |
| FR-20 | Notify the caregiver on mobile after escalation | Proposed phone notification opens the specific incident even if the caregiver view was closed. A prior cancellation suppresses it. |
| NFR-09 | Transparent simulation scope | Explain which device behaviour is simulated and the limits of the demo classifier |

---

The complete requirements, use cases and user stories are in the supporting documentation.

## 5. Interaction Design and Prototyping

### 5.1 User Flows

Three primary user flows were designed:
1. **Margaret — Normal monitoring:** Open app → see green status → check metrics → close app.
2. **Margaret — False alarm:** App detects fall → shows amber countdown → Margaret reads countdown → clicks I'm OK → returns to green.
3. **David — Alert response:** Sees red alert card → reads details → types note → acknowledges → sees success message.

### 5.2 State Transition Network

The alert workflow uses these states:
- **NORMAL:** No active incident.
- **DETECTED:** Fall classified; countdown begins (10 seconds).
- **CANCELLED:** User pressed I'm OK within countdown.
- **CONFIRMED:** User pressed Get Help Now.
- **ALERTED:** Countdown expired with no action; David notified.
- **ACKNOWLEDGED:** David responded to ALERTED or CONFIRMED.

The backend computes expiry from the incident timestamp on a status request.

### 5.3 Low-Fidelity Wireframes

Ten ASCII wireframes were produced covering:
1. My Monitoring — Normal
2. My Monitoring — Countdown
3. My Monitoring — Alerted
4. Caregiver Dashboard — Normal
5. Caregiver Dashboard — Active Alert
6. Incident History — Full table
7. Device Simulator — Step view
8. Device Simulator — Results table
9. About page
10. Navigation sidebar

### 5.4 High-Fidelity Prototype

The high-fidelity design system uses:
- **Primary:** `#0D6EFD` (blue) for action buttons
- **Success/Normal:** `#198754` (green) for safe state
- **Warning/Countdown:** `#FFC107` (amber) for alert state
- **Danger/Alerted:** `#DC3545` (red) for emergency state
- **Typography:** System font stack; minimum 18pt body for elderly interface
- **Spacing:** 8px base unit; 32px+ between major sections

The desktop design and implementation share the monitoring, cancellation and caregiver-acknowledgement flows. Presentation differences in typography, spacing and widget styling are acceptable. The prior About and simulator mockups need the revised copy in the Figma file. Streamlit's default component library was extended with custom CSS injection where needed for font sizes.

### 5.5 Heuristic Evaluation

A heuristic evaluation against Nielsen's 10 usability heuristics identified 8 findings. The highest-severity finding was **H7 (Flexibility and efficiency of use)**: the Device Simulator originally exposed all 56,651 test windows via a number input, which was unusable for demonstration. This was fixed by implementing a 30-window curated demo sequence with an Auto-run feature. Other findings included the absence of system status feedback during API calls (fixed with spinner overlays) and no visible confirmation that the device was actively monitoring (addressed by the status metric cards).

### 5.6 Accessibility design

The monitoring view uses large labels and controls, high-contrast states and visible text alongside icons. These design choices are guided by WCAG 2.2. Contrast, keyboard navigation and assistive technology remain evaluation checks.

---

### 5.7 Wearable and mobile concepts

The watch concept has two screens: a normal time display and a possible-fall alert. The watch vibrates at alert onset and shows a large, high-contrast 10-second demo countdown. A persistent “I’m OK” instruction points toward the single raised side button. One press during the countdown cancels the alert and returns the wearer to the clock. On expiry, the intended mobile design sends a phone notification. This is the entry point when the caregiver is away from the dashboard. Tapping the notification opens the specific incident, with the active alert and acknowledgement ahead of device status and recent incidents. A cancellation before expiry suppresses the proposed notification. The browser demo exposes the active alert in the dashboard using polling. The Figma storyboard shows the device states, and interactive wiring is pending. The desktop demo includes an explicit emergency-confirmation action. The watch intentionally uses automatic escalation and a single cancellation control. The 10 seconds illustrate the demo timing. A hardware study would evaluate the response interval, button reach and force before setting a deployment default. [Watch and phone storyboard in Figma](https://www.figma.com/design/lB5Bhsu7uRiuXY0BfwVERg/FallGuard-HCI-Prototype?node-id=17-2)

## 6. System Architecture and Implementation

### 6.1 Architecture Overview

FallGuard uses a three-tier architecture:
- **ML tier:** Python + Scikit-learn. Offline training (`train.py`), runtime inference via loaded Joblib pipeline.
- **Backend tier:** FastAPI (Python). RESTful API, SQLite via SQLAlchemy, alert state machine, incident management.
- **Frontend tier:** Streamlit multi-page app. Monitoring, caregiver dashboard, history, simulator and About pages.

All tiers run locally. No cloud services, no authentication (prototype only).

### 6.2 Backend API

| Endpoint | Method | Purpose |
|---|---|---|
| `/status` | GET | Current monitoring state, last prediction, battery level |
| `/simulate` | POST | Classify one demo window, create incident if fall |
| `/simulate/demo-windows` | GET | Curated 30-window demo sequence metadata |
| `/incidents` | GET | All incidents with optional filters |
| `/incidents/{id}/cancel` | POST | Cancel DETECTED incident |
| `/incidents/{id}/confirm` | POST | Confirm DETECTED incident as real emergency |
| `/incidents/{id}/acknowledge` | POST | Acknowledge ALERTED/CONFIRMED incident with note |

### 6.3 State Machine Implementation

`_compute_status()` in `backend/services/alert_service.py` computes the current state from the database without storing derived state:
1. Find the most recent active (non-cancelled, non-acknowledged) incident.
2. If none: return NORMAL.
3. If DETECTED and age < 10s: return DETECTED with remaining countdown.
4. If DETECTED and age ≥ 10s: auto-escalate to ALERTED (write to DB) and return ALERTED.
5. If CONFIRMED or ALERTED: return that state.

### 6.4 Frontend Architecture

The Streamlit frontend uses `st.navigation()` with five pages in `app_pages/`:
- `monitoring.py` — elderly user interface; `@st.fragment(run_every=1)` for live status
- `caregiver.py` — caregiver dashboard; `@st.fragment(run_every=3)` for alert polling
- `history.py` — incident history table with filters
- `simulator.py` — 30-window demo with `@st.fragment(run_every=0.5)` for auto-run
- `about.py` — model transparency and academic disclaimer

Fragment-to-page navigation (triggering a page switch from inside a fragment) is solved via session state flag + `st.rerun(scope="app")`.

### 6.5 Key Design Decisions

**Simulation feedback.** The Device Simulator shows the input index, demo classification and whether an incident was created.

**Countdown duration:** The countdown is set to 10 seconds for the demo (configurable via `COUNTDOWN_SEC` in `routes.py`). A production system would use a longer window (30–60 seconds) to give elderly users more time to respond.

**Server-side timing:** The countdown is computed server-side from the incident's `created_at` timestamp. The frontend only polls `/status` — there is no client-side timer. This ensures consistent state across multiple browser tabs and after page refresh.

---

## 7. Simulation Input and Scope

The browser demo uses SisFall-derived inputs and a Logistic Regression component to trigger simulated alerts. The classifier has not been validated for fall detection. The local simulator reads the files named x_test_3 and y_test_3 through its existing demo adapter. The model output acts as a trigger for the alert state machine. Event scores shown by a technical interface are uncalibrated outputs and carry no estimated real-world likelihood.

---

## 8. Evaluation

### 8.1 Evaluation Methods

The design inspection applies Nielsen’s ten usability heuristics to the alert workflow. It examines whether the status is visible, the language is familiar, the user can cancel an error, and the caregiver receives feedback after acknowledgement. Accessibility checks address legibility, colour-independent cues and interaction targets. Functional checks cover application behaviour under specified scenarios.

### 8.2 Functional evidence

The 11 existing API tests passed. A Streamlit walkthrough against FastAPI and an isolated SQLite database confirmed replay to countdown, false-alarm cancellation, timer expiry, caregiver acknowledgement and persistence in the history view.

### 8.3 Participant Evaluation Plan

A planned formative study uses task-based think-aloud sessions and post-task questions. A proposed post-session SUS questionnaire measures perceived usability. Example tasks include cancelling a staged alert at the watch, using a staged phone notification to locate and acknowledge the corresponding incident, and finding a previous incident. The included study templates contain no participant results.

---

## 9. Reflections and Future Work

### 9.1 What Worked Well

**HCI methodology added real value.** The structured user research process — even as a design exercise rather than live research — forced engagement with real user needs and produced design decisions that are demonstrably more user-centred than a technology-first approach would have produced. The "I'm OK" false alarm cancellation, the two-step emergency confirmation, and the simplified simulator feedback are all direct results of persona analysis and journey mapping.

**Server-side state management.** Computing the alert state server-side from timestamps rather than tracking it client-side eliminated a whole class of potential bugs and race conditions.

**Fragment architecture.** Using `@st.fragment(run_every=N)` instead of while-loops produced a stable, non-blocking frontend that works correctly across all pages.

### 9.2 Limitations

**Simulation scope.** The classifier is used to generate demonstration events. A deployment study would require a verified sensor pipeline and a separate validation protocol.

**Single user (prototype).** The system has no authentication. In a real system, Margaret's data would be private to her and David.

**No physical device.** The simulation replays historical recordings. Real deployment would require a Bluetooth-connected wearable and real-time streaming.

**Small demo dataset.** The simulator offers a repeatable 30-input sequence and a custom input index. The sequence supports the walkthrough.

### 9.3 Future Work

1. **Real usability evaluation:** Conduct the planned evaluation sessions (5–7 elderly, 5–7 caregivers), apply SUS, and iterate on the design.
2. **Validate the sensing pipeline:** Verify the data format and evaluate a model on correctly paired, representative sensor data.
3. **Real-time streaming:** Replace the simulator with a Bluetooth streaming pipeline from a real wearable.
4. **Authentication and multi-user support:** Add user accounts so multiple elderly/caregiver pairs can use the system independently.
5. **Mobile delivery and evaluation:** Implement phone push for escalated incidents, support tapping through to the relevant alert, and verify behaviour when the caregiver view is closed or notifications are disabled. Mobile push is a core design requirement.
6. **Longitudinal deployment study:** Evaluate whether elderly users maintain device wear rates over weeks, to examine when people choose to stop wearing the device.

---

## 10. Conclusion

FallGuard demonstrates the proposed alert workflow from wearer to caregiver as a local academic prototype. A short countdown gives the wearer a chance to cancel an erroneous alert. The caregiver can review the event, acknowledge it and revisit it in history. The supported design artefacts connect those interactions to scenario-based needs, task analysis and observable test cases. The watch and mobile concepts carry the same interaction into the intended context of use, with phone notification as the caregiver’s entry point after escalation.

---

## References

Benyon, D. (2019). *Designing User Experience: A Guide to HCI, UX and Interaction Design* (4th ed.). Pearson. [Publisher page](https://www.pearson.com/en-gb/subject-catalog/p/Benyon-Designing-User-Experience-A-guide-to-HCI-UX-and-interaction-design-4th-Edition/P200000003706?view=educator)

Dix, A., Finlay, J., Abowd, G. D., & Beale, R. (2004). *Human-Computer Interaction* (3rd ed.). Pearson. [Publisher page](https://www.pearson.com/en-gb/subject-catalog/p/Dix-Human-Computer-Interaction-3rd-Edition/P200000008804/9780130461094)

Bangor, A., Kortum, P., & Miller, J. (2008). An empirical evaluation of the System Usability Scale. *International Journal of Human–Computer Interaction*, 24(6), 574–594.

Brooke, J. (1996). SUS: A "Quick and Dirty" Usability Scale. *Usability Evaluation in Industry*, 189(194), 4–7.

NHS (2021). *Falls — Prevention*. NHS England. Retrieved from https://www.nhs.uk/conditions/falls/prevention/

Nielsen, J. (1994). *Usability Engineering*. Morgan Kaufmann.

NICE (2013). *Falls in older people: assessing risk and prevention*. NICE Guideline CG161. National Institute for Health and Care Excellence.

Sucerquia, A., López, J. D., & Vargas-Bonilla, J. F. (2017). *SisFall: A Fall and Movement Dataset*. Sensors, 17(1), 198. https://doi.org/10.3390/s17010198

W3C (2023). *Web Content Accessibility Guidelines (WCAG) 2.2*. W3C Recommendation. Retrieved from https://www.w3.org/TR/WCAG22/

---

*Report author: M. Adil Nadeem (BSEF23M509)  
Instructor: Dr. Mudassira Arshad  
Word count: See final exported report*
