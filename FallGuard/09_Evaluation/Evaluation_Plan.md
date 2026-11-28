# FallGuard — Participant usability evaluation plan

**Edition:** 28 November 2026

## Objective and participants

Run formative, task-based sessions with **10–15 representative users**. Recruit approximately 5–8 potential watch wearers and 5–7 family caregivers. Seek variation in dexterity, vision, living arrangements, phone familiarity and caregiving proximity. The separate discovery study targets 8–10 participants. Record any overlap and avoid treating returning users as unfamiliar with the interface.

Obtain the required approval and consent before recruitment and data collection. Stage all events while participants are seated. Provide breaks and access accommodations. No participant performs a fall or contacts real emergency services.

## Tasks

Use the matching scenario and interface. For the four-state Figma storyboard or phone mock, present transitions manually until a clickable prototype is available. A mocked vibration or notification tests comprehension, not real delivery or hardware timing.

| Task | Interface | Scenario and success criterion |
|---|---|---|
| W-01 | Intended watch | Identify the normal clock and then describe the possible-fall cue and time remaining. |
| W-02 | Intended watch | Cancel a staged false alarm using the raised button shown in the concept. Explain how the interface confirms cancellation. |
| W-03 | Intended watch | Let an alert expire and explain what the caregiver would see. Evaluate button force and response time on a later hardware build. |
| M-01 | Intended phone | Notice and interpret a mock notification while away from the dashboard, then identify the related incident. |
| M-02 | Intended phone | Locate acknowledgement and describe how to check that it was recorded. Locate a previous incident. |
| D-W1 | Desktop | Open My Monitoring and identify the current state and simulated battery. |
| D-W2 | Desktop | Cancel a staged false alarm within the 10-second demo window and verify the return to normal. |
| D-W3 | Desktop | Complete the two-step Get Help Now confirmation during a new staged countdown. |
| D-C1 | Desktop | Find an active incident and read its time, status and device details. |
| D-C2 | Desktop | Enter an optional note, acknowledge the alert and verify the saved outcome. |
| D-C3 | Desktop | Locate a previous cancelled or acknowledged incident using the status or cancellation filter. |

Present tasks in neutral language. Start the clock when the participant starts a task and stop at the defined outcome, timeout or request to stop. The desktop cancellation deadline is the 10-second demo countdown. Other times are observations, with assistance and timeouts reported separately.

## Measures and analysis

| Measure | Recording and interpretation |
|---|---|
| Task success | Record independent completion, assisted completion, or incomplete. Report counts and denominators per task and interface. |
| Time | Record elapsed time, distinguishing independent completion, assistance and timeout. Summarise with median and spread for small samples. |
| Errors | Count wrong presses, misread state, wrong incident, and recovery actions. |
| SUS | Use the standard ten statements after the interface being evaluated. Report on the 0–100 scale per interface, with counts and spread. |
| Open-ended interview | Ask what the alert meant, what the participant thought would happen next and what showed that a response was saved. Summarise themes and exceptions. |

Report desktop and device-concept results separately. The functional test record and the heuristic review already provide different types of evidence. Participant sessions will add observed user behaviour and perceived usability.

## Software tools for the next evaluation phase

Use [UXtweak](Usability_Testing_Tools.md) once the caregiver flow is clickable in Figma. Start at a staged notification and record whether the caregiver opens the correct incident and reaches the acknowledgement confirmation. Pair this with Lighthouse checks on the running browser dashboard and Colour Contrast Analyser checks on the watch and phone artwork. The [tool protocol](Usability_Testing_Tools.md) describes setup and what to record for each check.

## Conduct, fixes and re-test

1. Prepare and pilot consent, task cards, mock notifications and record sheets.
2. Run a 45–60 minute session with welcome, think-aloud tasks, SUS, open-ended interview and debrief. Use breaks as needed.
3. Group issues by consequence, frequency and recovery effort. Prioritise problems that affect cancellation, correct incident identification or acknowledgement.
4. Fix the top issues, record the change and rationale, then repeat the affected tasks and regression cases with the same scenarios. Note whether participants are new or returning.
5. Compare observed outcomes before and after changes using the same measures. Record remaining limitations.

Book actual study dates after approval and prototype readiness. Use the observation form, participant results worksheet, SUS questionnaire and evaluation summary worksheet. The later mobile build also requires MN-02 and MN-03 to measure delivery and cancellation suppression under realistic phone conditions.
