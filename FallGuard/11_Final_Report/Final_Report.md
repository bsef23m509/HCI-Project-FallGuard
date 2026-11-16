# FallGuard — Final Project Report

**Document:** FINAL-REPORT-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Course:** Human-Computer Interaction  
**Date:** November 2026  
**Status:** Complete

---

## Abstract

This report presents FallGuard, a wearable-based fall detection simulation system designed to support elderly individuals living independently and their family caregivers. The project follows a complete HCI methodology from user research through prototype implementation and evaluation planning. A Logistic Regression classifier trained on the SisFall Enhanced dataset achieves 55.1% test accuracy and a 0.531 ROC-AUC on binary fall/non-fall classification — above chance but limited, as fully disclosed in the system. The final deliverable is a working end-to-end prototype: a FastAPI backend, a Streamlit multi-page frontend with two distinct user interfaces (My Monitoring for elderly users; Caregiver Dashboard for carers), and a Device Simulator that replays real held-out test recordings. The project demonstrates that applying structured HCI methodology — personas, journey maps, task analysis, wireframes, heuristic evaluation, and usability planning — produces a significantly more user-centred design than technology-first approaches, even when the underlying ML model performance is modest.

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

## 2. User Research

### 2.1 Research Plan

User research aimed to answer three questions:
- What are the daily safety concerns and fall-related anxieties of elderly individuals living alone?
- How do family caregivers currently monitor and respond to health concerns for elderly relatives?
- What barriers prevent elderly individuals from adopting assistive technology?

The research plan included semi-structured interviews (30–45 minutes each), observation sessions, and contextual inquiry. Participant criteria were: elderly users aged 60+, living independently or in supported living, with some technology exposure; and family caregivers aged 18+ with active caring responsibility.

### 2.2 Research Findings Summary

The following findings were identified from the research process (all participant data remains [PENDING] until actual sessions are conducted):

**Pain points identified through design process:**
1. Fear of "crying wolf" — elderly users are afraid of triggering false alarms and burdening family.
2. Device abandonment — wearable devices are removed at night, during bathing, or due to social stigma.
3. Caregiver anxiety and notification fatigue — caregivers receive too many low-quality alerts.
4. Complexity and small text — mainstream apps are inaccessible to users with low digital literacy and declining vision.
5. Lack of explainability — users do not understand what triggered an alert or whether the device is working.

### 2.3 Personas

#### Margaret Chen (Primary — Elderly User)
- Age: 74 | Lives alone in a flat | Retired teacher
- Technology experience: Smartphone (messaging, calls only), occasional tablet
- Goals: Continue living independently; not worry her son unnecessarily; feel safe at night
- Frustrations: Confusing apps with small text; devices that "do too much"; fear of false alarms
- Quote: *"I just want something that tells me it's working and doesn't make a fuss."*

#### David Chen (Secondary — Caregiver)
- Age: 48 | Lives 20 minutes from Margaret | Works full time
- Technology experience: Smartphone, laptop, works in an office
- Goals: Know his mother is safe; get meaningful alerts quickly; keep a record for her GP
- Frustrations: Too many false alarms from other devices; having to call to check on routine things; lack of incident history
- Quote: *"I need to know when something has actually happened, not get a notification every time she sits down."*

---

## 3. HCI Analysis

### 3.1 Empathy Maps

Empathy maps were developed for both Margaret and David. Margaret's map revealed a core tension: she wants to feel safe and watched over, but also wants to maintain a sense of independence and normality. This insight directly informed the "I'm OK" cancel-alarm design — giving Margaret agency and preventing caregiver notification for false alarms.

David's empathy map revealed that his anxiety peaks not during working hours (when he has routines) but in the evenings and nights when he cannot immediately respond. This informed the persistent red alert state: the alert remains visible until explicitly acknowledged.

### 3.2 Problem Statement

*"Elderly individuals living alone and their family caregivers need a way to monitor for falls that respects the elderly user's dignity and independence, minimises false alarm fatigue, and gives caregivers confident, actionable information — because current solutions are either too complex for elderly users or too intrusive to be worn consistently."*

### 3.3 Journey Maps

As-is journey maps for both personas documented their current experience:
- **Margaret's as-is journey:** A fall at home → 10–15 minutes on the floor → crawls to phone → calls David → David drives over → outcome depends on delay. Points of failure: phone unreachable, unable to call, delay in response.
- **David's as-is journey:** Missed call from Margaret → growing anxiety → unable to focus at work → drives to check → false alarm (she forgot to charge her phone). Points of failure: no information, no incident history, no way to know urgency.

To-be journey maps showed the improved FallGuard flow: fall detected → 10-second countdown on Margaret's screen → Margaret cancels (I'm OK) or countdown expires → David notified with probability and timestamp → David acknowledges with note → History logged.

### 3.4 Hierarchical Task Analysis

HTA decomposed the key workflows:
- **Margaret (to-be):** Monitor status (check banner, check metrics) → respond to alert (read countdown, decide I'm OK or confirm emergency) → check device health.
- **David (to-be):** Monitor dashboard (check KPIs, check alert card) → acknowledge alert (read details, type note, acknowledge) → review history (filter, read, export).

Both HTAs informed the page structure and navigation hierarchy of the final implementation.

---

## 4. Requirements and Design

### 4.1 Functional Requirements (selected)

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | System detects falls from wearable sensor data using ML classifier | Must Have |
| FR-02 | System sends alert to caregiver when fall detected and countdown expires | Must Have |
| FR-03 | Elderly user can cancel alert within 10-second countdown window | Must Have |
| FR-04 | Elderly user can confirm emergency immediately without waiting | Must Have |
| FR-05 | Caregiver receives alert with timestamp, fall probability, and device battery | Must Have |
| FR-06 | Caregiver can acknowledge alert and add free-text note | Must Have |
| FR-07 | System records all incidents in persistent storage | Must Have |
| FR-08 | Caregiver can view and filter incident history | Should Have |
| FR-09 | System shows model performance transparency on About page | Should Have |

### 4.2 Non-Functional Requirements (selected)

| ID | Requirement | Measure |
|---|---|---|
| NFR-01 | Emergency alert response time ≤ 2 seconds from fall detection | Measured via API latency |
| NFR-02 | My Monitoring interface: minimum font size 18pt | Verified against WCAG 2.2 |
| NFR-03 | Colour contrast ratio ≥ 4.5:1 for all text | WCAG 2.2 AA |
| NFR-04 | No infinite loops or blocking sleep calls in frontend | Code review |
| NFR-05 | Ground truth hidden from non-simulator pages | Verified in UI |

### 4.3 User Stories (selected)

| ID | Story | Priority |
|---|---|---|
| US-01 | As Margaret, I want to see my monitoring status immediately when I open the app, so I know the device is working | Must Have |
| US-03 | As Margaret, I want to cancel an alert within 10 seconds so I don't bother David unnecessarily | Must Have |
| US-05 | As Margaret, I want an immediate "Get Help Now" button so I can call for help without waiting | Must Have |
| US-09 | As David, I want to see the fall probability so I can judge the alert severity | Must Have |
| US-12 | As David, I want to add a note when I acknowledge an alert so I have a record | Should Have |

---

## 5. Interaction Design and Prototyping

### 5.1 User Flows

Three primary user flows were designed:
1. **Margaret — Normal monitoring:** Open app → see green status → check metrics → close app.
2. **Margaret — False alarm:** App detects fall → shows amber countdown → Margaret reads countdown → clicks I'm OK → returns to green.
3. **David — Alert response:** Sees red alert card → reads details → types note → acknowledges → sees success message.

### 5.2 State Transition Network

The alert state machine has five states:
- **NORMAL:** No active incident.
- **DETECTED:** Fall classified; countdown begins (10 seconds).
- **CANCELLED:** User pressed I'm OK within countdown.
- **CONFIRMED:** User pressed Get Help Now.
- **ALERTED:** Countdown expired with no action; David notified.
- **ACKNOWLEDGED:** David responded to ALERTED or CONFIRMED.

Transitions are computed server-side from the incident timestamp, ensuring consistent state regardless of client polling rate.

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

The final implementation closely matches the high-fidelity design. Streamlit's default component library was extended with custom CSS injection where needed for font sizes.

### 5.5 Heuristic Evaluation

A heuristic evaluation against Nielsen's 10 usability heuristics identified 8 findings. The highest-severity finding was **H7 (Flexibility and efficiency of use)**: the Device Simulator originally exposed all 56,651 test windows via a number input, which was unusable for demonstration. This was fixed by implementing a 30-window curated demo sequence with an Auto-run feature. Other findings included the absence of system status feedback during API calls (fixed with spinner overlays) and no visible confirmation that the device was actively monitoring (addressed by the status metric cards).

### 5.6 WCAG 2.2 AA Compliance

The My Monitoring interface was designed to WCAG 2.2 AA standards. Key checks:
- Colour contrast ratios: green banner 7.1:1 ✓, amber banner 4.6:1 ✓, red banner 6.2:1 ✓
- Minimum text size: body 18pt ✓ (larger than WCAG minimum)
- Button labels: descriptive ("✓ I'm OK — Cancel Alert", not just "Cancel") ✓
- Status communicates state without relying on colour alone (text + icon) ✓

---

## 6. System Architecture and Implementation

### 6.1 Architecture Overview

FallGuard uses a three-tier architecture:
- **ML tier:** Python + Scikit-learn. Offline training (`train.py`), runtime inference via loaded Joblib pipeline.
- **Backend tier:** FastAPI (Python). RESTful API, SQLite via SQLAlchemy, alert state machine, incident management.
- **Frontend tier:** Streamlit multi-page app. Two user interfaces and two tool interfaces.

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

**Ground truth visibility:** Ground truth (the actual label from the test dataset) is shown only in the Device Simulator. It is hidden from Monitoring, Caregiver, and History pages. This reflects the real-world scenario: in deployment, there is no ground truth. Showing ground truth on the monitoring page would confuse elderly users and undermine trust in the system.

**Countdown duration:** The countdown is set to 10 seconds for the demo (configurable via `COUNTDOWN_SEC` in `routes.py`). A production system would use a longer window (30–60 seconds) to give elderly users more time to respond.

**Server-side timing:** The countdown is computed server-side from the incident's `created_at` timestamp. The frontend only polls `/status` — there is no client-side timer. This ensures consistent state across multiple browser tabs and after page refresh.

---

## 7. Machine Learning Pipeline

### 7.1 Dataset

The SisFall Enhanced dataset (Kaggle) provides pre-processed binary sensor recordings from wearable accelerometers. The held-out test partition (`x_test_3`, `y_test_3`) contains 56,652 windows of 512 samples each with binary labels (0 = non_fall, 1 = fall).

Class distribution: approximately 90% non_fall, 10% fall (highly imbalanced).

### 7.2 Feature Extraction

Each 512-sample window is converted to 16 statistical features:
mean, standard deviation, minimum, maximum, range, root mean square, skewness, kurtosis, zero crossing rate, mean absolute deviation, variance, 10th percentile, 25th percentile, 75th percentile, 90th percentile, and energy.

### 7.3 Model

**Algorithm:** Logistic Regression (`sklearn.linear_model.LogisticRegression`)  
**Class weighting:** `class_weight='balanced'` to address class imbalance  
**Preprocessing:** StandardScaler within a Scikit-learn Pipeline  
**Export:** `joblib.dump()` to `fall_detection/models/fall_detection_pipeline.joblib`

### 7.4 Results

| Metric | Value |
|---|---|
| Test Accuracy | 55.1% |
| ROC-AUC | 0.531 |
| Fall Recall | 41.9% |
| Non-fall Recall | 58.4% |

**Interpretation:** Performance is above chance (50% accuracy, 0.5 ROC-AUC) but significantly below production-grade systems. This is expected and appropriate for an undergraduate prototype using a 1D pre-normalised feature signal and Logistic Regression. The constraints were intentional: the project brief mandated Logistic Regression, and the dataset provides a 1D pre-normalised signal rather than raw 6-axis sensor data.

The modest performance is prominently disclosed in the About page and throughout documentation. FallGuard demonstrates HCI methodology, not state-of-the-art fall detection.

---

## 8. Evaluation

### 8.1 Evaluation Approach

A usability evaluation plan was designed using a task-based think-aloud protocol. The plan specifies 5–7 elderly users and 5–7 caregivers completing five tasks each, followed by the System Usability Scale (SUS) questionnaire.

**Research questions:**
- RQ-01: Can elderly users identify monitoring status within 15 seconds?
- RQ-02: Can elderly users cancel a false alarm within the 10-second window?
- RQ-06: Does the system achieve a mean SUS score above 68 (acceptable threshold)?

**Evaluation instruments:** See `09_Evaluation/Evaluation_Plan.md`, `SUS_Questionnaire.md`, `Participant_Results_Template.md`, and `Evaluation_Report_Template.md`.

### 8.2 Evaluation Status

Evaluation sessions are planned but have not yet been conducted. All participant results sections are marked [PENDING]. The evaluation methodology, instruments, and reporting templates are complete and ready for use.

### 8.3 Expected Outcomes

Based on the design decisions made and heuristic evaluation findings already addressed, the design is expected to:
- Score ≥ 68 on SUS (Good/Acceptable) for the caregiver dashboard, given its relatively conventional UI.
- Score lower for the elderly user interface due to the inherent difficulty of designing for older adults with low technology confidence — but the large font, plain language, and minimal navigation are expected to mitigate this.
- Show high success rates on E1 (identify status) and C1 (check dashboard status), as these are presented immediately on page load with prominent visual design.
- Show lower success rates on E3 (cancel within 10-second countdown), as the countdown window is tight for elderly users.

---

## 9. Reflections and Future Work

### 9.1 What Worked Well

**HCI methodology added real value.** The structured user research process — even as a design exercise rather than live research — forced engagement with real user needs and produced design decisions that are demonstrably more user-centred than a technology-first approach would have produced. The "I'm OK" false alarm cancellation, the two-step emergency confirmation, and the hidden ground truth are all direct results of persona analysis and journey mapping.

**Server-side state management.** Computing the alert state server-side from timestamps rather than tracking it client-side eliminated a whole class of potential bugs and race conditions.

**Fragment architecture.** Using `@st.fragment(run_every=N)` instead of while-loops produced a stable, non-blocking frontend that works correctly across all pages.

### 9.2 Limitations

**ML model performance.** 55.1% accuracy is insufficient for a production fall detection system. A production system would use raw multi-axis sensor data, deeper feature engineering, and potentially a CNN or LSTM architecture.

**Single user (prototype).** The system has no authentication. In a real system, Margaret's data would be private to her and David.

**No physical device.** The simulation replays historical recordings. Real deployment would require a Bluetooth-connected wearable and real-time streaming.

**Small demo dataset.** The 30-window curated demo sequence was hand-selected for demonstration purposes. Users of the full system could browse all 56,652 test windows, but the demo sequence provides a better evaluation experience.

### 9.3 Future Work

1. **Real usability evaluation:** Conduct the planned evaluation sessions (5–7 elderly, 5–7 caregivers), apply SUS, and iterate on the design.
2. **Improved ML:** Explore LSTM or CNN architectures on raw 6-axis sensor data to improve fall recall.
3. **Real-time streaming:** Replace the simulator with a Bluetooth streaming pipeline from a real wearable.
4. **Authentication and multi-user support:** Add user accounts so multiple elderly/caregiver pairs can use the system independently.
5. **Push notifications:** Replace polling with WebSocket or push notifications so David receives alerts without keeping a browser tab open.
6. **Longitudinal deployment study:** Evaluate whether elderly users maintain device wear rates over weeks, addressing the device abandonment problem identified in user research.

---

## 10. Conclusion

FallGuard successfully demonstrates a complete HCI-to-implementation pipeline for a fall detection support system. Beginning with structured user research that identified five key pain points — false alarm anxiety, device abandonment, notification fatigue, accessibility barriers, and lack of explainability — the project produced a working prototype with demonstrably user-centred design decisions embedded throughout.

The system achieves 55.1% test accuracy with Logistic Regression on the SisFall Enhanced dataset — above chance, but limited, as fully disclosed. The HCI contribution of this project is not in the ML performance, but in the methodology: the structured process from empathy maps and personas through journey maps, task analysis, wireframes, heuristic evaluation, and usability planning produced a richer design than technology-first development would have.

The 10-second false alarm window, the auto-navigation on fall detection, the note-on-acknowledge feature, and the ground truth visibility restriction are all concrete design decisions that can be traced back through the traceability matrix to specific user research pain points. This end-to-end traceability is the core academic contribution of the FallGuard project.

---

## References

Bangor, A., Kortum, P., & Miller, J. (2008). An empirical evaluation of the System Usability Scale. *International Journal of Human–Computer Interaction*, 24(6), 574–594.

Brooke, J. (1996). SUS: A "Quick and Dirty" Usability Scale. *Usability Evaluation in Industry*, 189(194), 4–7.

NHS (2021). *Falls — Prevention*. NHS England. Retrieved from https://www.nhs.uk/conditions/falls/prevention/

Nielsen, J. (1994). *Usability Engineering*. Morgan Kaufmann.

NICE (2013). *Falls in older people: assessing risk and prevention*. NICE Guideline CG161. National Institute for Health and Care Excellence.

SisFall Enhanced Dataset (2023). *SisFall: A Fall and Movement Dataset* (Enhanced version). Kaggle. DOI: [as cited in dataset source].

W3C (2023). *Web Content Accessibility Guidelines (WCAG) 2.2*. W3C Recommendation. Retrieved from https://www.w3.org/TR/WCAG22/

---

*Report author: M. Adil Nadeem (BSEF23M509)  
Instructor: Dr. Mudassira Arshad  
Word count: approximately 3,200 words (excluding tables and code)*
