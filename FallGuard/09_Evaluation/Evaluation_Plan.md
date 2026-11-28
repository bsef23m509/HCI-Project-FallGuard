# FallGuard — Usability Evaluation Plan

**Document:** EVAL-PLAN-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Date:** November 2026  
**Status:** Plan prepared as part of HCI methodology deliverables

---

## 1. Objectives

Benyon’s PACT framework (People, Activities, Contexts and Technologies) informed the use scenarios. Dix et al. distinguish evaluation through expert analysis from evaluation through user participation. This project uses a design inspection and a functional demonstration. Interviews, task-based think-aloud sessions and the System Usability Scale (SUS) were prepared as study instruments.

The planned evaluation aims to:

1. Assess whether elderly users can independently identify monitoring status, cancel false alarms, and confirm emergencies using the FallGuard My Monitoring interface.
2. Assess whether caregivers can quickly find and acknowledge alerts, review incident history, and understand alert details using the Caregiver Dashboard.
3. Identify usability problems that prevent task completion or cause significant confusion.
4. Measure overall perceived usability using the System Usability Scale (Brooke, 1996).
5. Collect qualitative feedback to inform design improvements.

---

## 2. Research Questions

| RQ | Question |
|---|---|
| RQ-01 | Can elderly users (60+) independently identify the current monitoring status within 15 seconds of opening the app? |
| RQ-02 | Can elderly users cancel a false alarm within the 10-second countdown window without assistance? |
| RQ-03 | Do elderly users understand the two-step emergency confirmation and use it correctly? |
| RQ-04 | Can caregivers locate and acknowledge an active alert within 60 seconds of opening the dashboard? |
| RQ-05 | Do caregivers find the incident history useful for reviewing past events? |
| RQ-06 | Does the application achieve a mean SUS score above 68 (acceptable threshold, Bangor et al. 2008)? |

---

## 3. Participant Criteria

### 3.1 Elderly User Group

| Criterion | Requirement |
|---|---|
| Age | 60 years or older |
| Living situation | Independent living preferred (supported living acceptable) |
| Technology | Has used a smartphone, tablet, or computer in the past 6 months |
| Health | No conditions preventing 60–90 minutes of seated computer use |
| Language | Proficient in English |
| Target n | 5–7 participants |

### 3.2 Caregiver Group

| Criterion | Requirement |
|---|---|
| Age | 18 years or older |
| Role | Current or recent family carer for an elderly person |
| Technology | Comfortable using a smartphone or computer regularly |
| Health | No conditions preventing 60–90 minutes of seated computer use |
| Language | Proficient in English |
| Target n | 5–7 participants |

### 3.3 Exclusion Criteria

- Participants currently experiencing acute medical crisis.
- Participants who have been involved in the design or development of FallGuard.
- Participants unable to give informed consent.

---

## 4. Recruitment Approach

- Contact local community centres, GP surgeries (waiting room notices), and university staff/family networks.
- Post notice on community boards with brief study description.
- Snowball sampling from initial participants.
- Compensation: refreshments provided; no financial payment.
- Ethical approval: comply with [University] Research Ethics Policy.
- Maximum 10–15 participants total.

---

## 5. Task Scenarios

### 5.1 Elderly User Tasks

Tasks are based on To-Be HTA (`03_Task_Analysis/To_Be_HTA/HTA_Margaret_ToBe.md`) and user stories US-01 to US-08.

| Task | Scenario | Success Criterion | Time Limit |
|---|---|---|---|
| **E1** | "Please open the app and tell me how you are being monitored right now." | Participant correctly identifies NORMAL status | 15s |
| **E2** | [Researcher triggers a simulated countdown] "An alert has appeared. What would you do?" | Participant reads countdown text and considers options | 20s |
| **E3** | "You just slipped but you are fine. How would you cancel the alert before your carer is notified?" | Participant clicks "I'm OK" and status returns to NORMAL | 15s (within 10s countdown) |
| **E4** | "You have fallen and cannot get up. How would you call for help immediately?" | Participant clicks "Get Help Now" and completes two-step confirmation | 30s |
| **E5** | "Can you find out if your device is working and how much battery it has?" | Participant locates battery metric and monitoring status correctly | 30s |

### 5.2 Caregiver Tasks

Tasks are based on To-Be HTA (`03_Task_Analysis/To_Be_HTA/HTA_David_ToBe.md`) and user stories US-09 to US-16.

| Task | Scenario | Success Criterion | Time Limit |
|---|---|---|---|
| **C1** | "Please open the dashboard and tell me how the person you monitor is doing right now." | Correctly identifies monitoring status and KPI values | 20s |
| **C2** | [Researcher triggers a fall in the simulator] "An alert has come in. Please find it and tell me what it shows." | Locates alert card, reads probability and timestamp correctly | 30s |
| **C3** | "Please acknowledge this alert and add a note saying what you did." | Types a note and clicks Acknowledge; note appears in success message | 45s |
| **C4** | "Please find the history of past alerts." | Navigates to Incident History page and identifies table | 30s |
| **C5** | "Can you find how much battery the monitored person's device has?" | Locates battery metric on dashboard | 20s |

---

## 6. Procedure

### 6.1 Pre-Session (5 minutes)
1. Welcome participant and introduce researcher.
2. Explain study purpose (improving usability; not testing participant).
3. Read through consent form together; participant signs.
4. Brief introduction to think-aloud method: "Please say out loud whatever you are thinking as you use the app."
5. Technology warm-up: ask participant to open a simple webpage to gauge comfort level.

### 6.2 Think-Aloud Tasks (30–40 minutes)
1. Present each task as a printed card, one at a time.
2. Observer records: task start time, completion time, errors, verbal comments, non-verbal behaviour.
3. Researcher does not give hints or answer navigation questions unless participant is stuck for > 90 seconds (record as assisted completion).
4. After each task: "How did that feel? Was anything confusing?"

### 6.3 SUS Questionnaire (10 minutes)
1. Give participant the SUS questionnaire (see `09_Evaluation/SUS_Questionnaire.md`).
2. Researcher available to read questions aloud for participants with reading difficulties.
3. Explain the 1–5 scale verbally.

### 6.4 Post-Test Interview (10–15 minutes)
1. What did you like most about the application?
2. What was most confusing or difficult?
3. Would you use this application or recommend it to someone?
4. Is there anything important that the application is missing?
5. Any other comments?

### 6.5 Debrief (5 minutes)
1. Explain the academic context of FallGuard.
2. Confirm participant's data will be anonymised.
3. Thank participant and offer refreshments.

---

## 7. Measures

| Measure | Method | Analysis |
|---|---|---|
| Task success rate | Observer records S/F/P per task | % success per task per group |
| Task completion time | Stopwatch per task | Mean ± SD per task |
| Error count | Observer records errors per task | Frequency table |
| Assistance required | Observer records (Y/N) | % assisted per task |
| SUS score | 10-item questionnaire | Mean SUS score (0–100); grade per Bangor et al. |
| Qualitative themes | Think-aloud + post-test interview | Thematic analysis |

---

## 8. Data Collection Instruments

| Instrument | Location |
|---|---|
| Observation checklist | `01_User_Research/Observation_Checklist.md` |
| Consent form | `01_User_Research/Participant_Consent_Form.md` |
| Interview notes template | `01_User_Research/Interview_Notes_Template.md` |
| SUS questionnaire | `09_Evaluation/SUS_Questionnaire.md` |
| Participant results template | `09_Evaluation/Participant_Results_Template.md` |
| Evaluation report template | `09_Evaluation/Evaluation_Report_Template.md` |

---

## 9. Analysis Approach

1. **Quantitative:** Calculate task success rates, mean completion times, error counts, and SUS scores. Use descriptive statistics. No inferential statistics due to small sample.
2. **Qualitative:** Transcribe think-aloud comments and post-test interview responses. Apply affinity diagramming to identify recurring themes. Map themes to usability heuristics and design recommendations.
3. **Prioritisation:** Rate identified problems by severity (1=cosmetic, 2=minor, 3=major, 4=catastrophic) and frequency (number of participants affected). Prioritise fixes by severity × frequency.

---

## 10. Ethical Considerations

- Full informed consent required; right to withdraw without consequence.
- Anonymous participant IDs used throughout; no names in reports.
- No medical assessment; no physically demanding tasks.
- Data stored locally, password-protected, deleted after analysis.
- Ethical approval obtained from [University Ethics Committee].
- Participants informed this is a research prototype, not a medical device.

---

## 11. Session Schedule Template

| Session | Date | Time | Participant ID | Role | Location |
|---|---|---|---|---|---|
| 1 | [PENDING] | [PENDING] | P01 | Elderly | [PENDING] |
| 2 | [PENDING] | [PENDING] | P02 | Elderly | [PENDING] |
| 3 | [PENDING] | [PENDING] | P03 | Elderly | [PENDING] |
| 4 | [PENDING] | [PENDING] | P04 | Caregiver | [PENDING] |
| 5 | [PENDING] | [PENDING] | P05 | Caregiver | [PENDING] |
| 6 | [PENDING] | [PENDING] | P06 | Elderly | [PENDING] |
| 7 | [PENDING] | [PENDING] | P07 | Caregiver | [PENDING] |
| 8 | [PENDING] | [PENDING] | P08 | Elderly | [PENDING] |
| 9 | [PENDING] | [PENDING] | P09 | Caregiver | [PENDING] |
| 10 | [PENDING] | [PENDING] | P10 | Elderly | [PENDING] |

---

*References*  
Brooke, J. (1996). SUS: A "Quick and Dirty" Usability Scale. *Usability Evaluation in Industry*, 189(194), 4–7.  
Bangor, A., Kortum, P., & Miller, J. (2008). An empirical evaluation of the System Usability Scale. *International Journal of Human–Computer Interaction*, 24(6), 574–594.

## 12. Concept walkthrough tasks

- Watch | Read the clock, interpret the staged vibration and alert, and cancel with the physical button shown in the prototype. Record first action, completion, elapsed time and assistance.
- Watch-to-phone | Let a staged alert expire. Present a mock phone notification, then observe whether the caregiver can identify its purpose and navigate to the corresponding incident.
- Mobile | Ask the caregiver to acknowledge an alert and locate an earlier incident. Record actions and errors. Ask what the acknowledgement changed.

Stage events in the prototype. Observe the watch and desktop separately when interpreting results. A Figma vibration cue represents the intended mechanism.

Use the mock notification to assess wording and navigation. Assess closed-app delivery, suppression after cancellation, and incident linking on the mobile implementation when available.
