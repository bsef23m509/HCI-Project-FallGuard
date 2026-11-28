# FallGuard
## Wearable fall-alert simulation and caregiver dashboard

**Final project report · Human–Computer Interaction**\
**M. Adil Nadeem · BSEF23M509**\
**Instructor:** Dr. Mudassira Arshad\
**Edition:** 28 November 2026

## Abstract

FallGuard explores what should happen after a possible fall, from the wearer’s chance to cancel through caregiver acknowledgement and incident history. It combines a local Streamlit demonstration with a static Figma storyboard for the intended watch and mobile experience. Scenario-based HCI artefacts inform the requirements, state model and interface. A four-state storyboard describes the intended devices. A separate desktop test run verified the core interaction and exposed a deadline edge case. Participant research, physical sensing and live phone delivery are described in the evaluation and implementation plans.

## 1. Problem and scope

A wearer may be unable to reach a phone or make a precise touch gesture when an alert interrupts daily activity. A family caregiver may be away from the dashboard and need to know which incident requires attention. FallGuard’s design gives the wearer a simple cancellation action and the caregiver a clear route to the alert.

The primary use case is an older adult living at home and a family caregiver checking remotely. A person recovering at home could use a similar workflow with a separately evaluated support arrangement. A care home or ward would need multi-resident access, identity, privacy and escalation arrangements. Those contexts are outside the single-pair academic demo.

## 2. Context of use and HCI method

Benyon’s PACT framework structures the context. Dix and colleagues distinguish expert analysis from participant evaluation. The project uses scenario-based design, heuristic inspection and functional verification. Participant interviews and task-based sessions have been designed for future execution.

| PACT dimension | Applied to FallGuard |
|---|---|
| People | Margaret represents an independent wearer with intermittent hand stiffness. David represents a remote family responder managing interruptions. |
| Activities | Check status, interpret a possible fall, cancel an error, review an alert, acknowledge and consult history. |
| Contexts | A wearer at home or outdoors. A caregiver between meetings, away from a desk or sharing responsibility with family. |
| Technologies | Watch display, vibration and one physical button in the intended design. Notification and caregiver view on a phone. Streamlit for the local simulation. |

The empathy maps organise illustrative say, think, do and feel material. The two personas include comparison profiles for outdoor glare, reduced vision, a co-resident partner and relatives sharing care. These comparisons shaped the tactile cancellation action and incident-specific notification. They do not represent recruited participants.

### From the as-is journey to the to-be task

An as-is household depends on a phone being within reach, someone noticing a call and remembering follow-up. Margaret’s to-be task is to notice the cue, read the time and cancel if safe. David’s task is to open the correct incident, review time and state, acknowledge and check history. The HTAs identify where a missed cue or ambiguous status would interrupt the flow. The full design sequence and artefact index are in the Design Rationale.

## 3. Requirements and design

The requirements apply MoSCoW priorities. Core browser requirements cover replay, visible countdown, cancellation and escalation, acknowledgement, failure feedback and history. The mobile design treats phone push as a must-have. Non-functional requirements cover accessible feedback, privacy, reproducibility and separate delivery timing.

| Need | Design decision | Evidence or evaluation |
|---|---|---|
| Correct an erroneous alert | FR-05, one cancellation action with visible feedback | Desktop DC-05 and DC-14. Proposed watch task W-02. |
| Notice an escalation | FR-07 and FR-20, visible in-app alert in the demo and an incident-specific notification in the intended product | Desktop DC-06. Mobile checks MN-01 to MN-03. |
| Record that the alert was seen | FR-12 and FR-15, acknowledgement and durable history | Desktop DC-07, DC-08 and DC-13. |
| Read and act under interruption | Large timer, plain language, text accompanying colour and deliberate desktop confirmation | Heuristic inspection. Planned WCAG and physical-control checks. |

The traceability workbook links all 15 use cases to stories and checks. It distinguishes desktop evidence from planned device and participant evaluation.

## 4. Watch, phone and desktop scenarios

### Intended watch and mobile experience

The normal state shows a clock. On a possible fall, the watch would vibrate and show a high-contrast timer and a persistent “I’m OK” instruction pointing to the raised side button. One press before expiry cancels the incident and suppresses push. If the timer expires, the intended phone notification reaches the caregiver even with the view closed. The message stays generic on a locked screen. Tapping it opens the specific incident, where time, status and acknowledgement appear before device details and recent history. If notifications are disabled, the caregiver can still find the incident in the app.

The [Figma storyboard](https://www.figma.com/design/lB5Bhsu7uRiuXY0BfwVERg/FallGuard-HCI-Prototype?node-id=17-2) contains the normal and alert watch states and the active and acknowledged phone states. The notification is described in the prototype specification. The storyboard is static. Interactive wiring and hardware and delivery testing are future work. The ten seconds shown in the artwork illustrate the desktop interval; wearers will help determine the physical-watch setting.

### Working desktop simulation

1. Replay a curated input until it stages a possible fall and opens My Monitoring.
2. Cancel with I’m OK during the 10-second demo countdown, explicitly confirm with the two-step Get Help Now action, or let the timer expire and the next status poll expose the alert.
3. Open Caregiver Dashboard, review the incident, enter an optional note and acknowledge.
4. Verify the outcome in Incident History, with filters for status and cancellation.

The browser alert is simulated and stays within the app. Acknowledgement records receipt, while any check-in or real response happens separately.

## 5. Architecture and implementation

SisFall-derived replay inputs enter an existing Logistic Regression demo trigger. FastAPI handles incident actions and computes the countdown from a stored timestamp. SQLite persists records and notes. Streamlit presents the monitoring, caregiver, history, simulator and About views. The monitoring view polls roughly once a second and the caregiver view roughly every five seconds. A status poll after expiry advances the desktop incident to ALERTED. Confirming manually records the confirmation time and enters the same ALERTED state.

The original SisFall Enhanced files contain three-column one-hot labels. The retained adapter segments the replay inputs into 512-value sequences for the demonstration. Earlier model metrics from the legacy interpretation were removed. The classifier has not been validated for fall detection. The About page explains the scope and the user manual describes how to run the replay.

The project has Git checkpoints on 16 and 28 November 2026 and a [Jira milestone view](https://fall-detection-hci.atlassian.net/issues/?jql=project%20%3D%20SCRUM%20AND%20labels%20%3D%20fallguard-milestone%20ORDER%20BY%20key%20ASC) that links the design and implementation work. A two-week increment cadence is the development guideline. Git and Jira provide traceability for recorded work. They do not establish scheduled sprint demos or instructor access.

## 6. Evaluation and results

| Method | Evidence |
|---|---|
| Functional/API | The 11 existing API tests passed. Fifteen targeted desktop checks covered replay, visible countdown, cancellation, expiry, acknowledgement, history, persistence and errors. Fourteen matched the defined expected outcome. |
| Deadline edge case | DC-14 accepted a direct late cancellation before the next status poll advanced the incident. The next implementation should enforce the deadline at the action endpoint and process escalation independently. Retest before, at and after expiry. |
| Heuristic design inspection | Nielsen’s heuristics informed the inspection of status, cancellation, confirmation, feedback and error recovery. Selected watch-artwork contrast was checked. Full accessibility conformance remains unassessed. |
| Participant study | Plan task-based sessions with 10–15 representative users. Record completion, elapsed time, errors, assistance, SUS and an open-ended interview, then fix the top problems and re-test. Participant observations and SUS scores are not available. |

AppTest exercised the real Streamlit pages through a FastAPI test client with a temporary SQLite file. Expiry was tested by setting an earlier incident timestamp and polling status. This provides functional evidence rather than real-device timing. The Test Results document records all observed outcomes.

### Software tools for the next evaluation phase

| Tool | Planned application |
|---|---|
| Colour Contrast Analyser | Measure contrast for the watch countdown and cancel instruction, and for the phone notification. |
| Lighthouse | Flag accessibility issues on the running caregiver dashboard at desktop and narrow browser widths. Follow up manually on keyboard focus and dynamic feedback. |
| UXtweak | Once the Figma flow is clickable, measure whether caregivers open the correct incident and reach acknowledgement from a staged notification. |

The [usability testing tools protocol](../09_Evaluation/Usability_Testing_Tools.md) records the setup, evidence to capture and scope of each check.

## 7. Future development and evaluation sequence

| Stage | Activities and evidence to collect |
|---|---|
| Discovery | Interview or survey 8–10 target users, observe safe current practices, and refine empathy maps, personas, journey maps and task models from that evidence. |
| Design validation | Review low-fidelity designs with users, wire the Figma transitions and verify cancellation, expiry and acknowledgement. Use WCAG guidance for the web and mobile inspection. |
| Desktop reliability | Enforce the server deadline for cancellation, process escalation without relying on a status poll, and re-test the deadline and error paths. |
| Hardware and mobile | Choose a phone sensor or an accelerometer/gyroscope prototype. Use safe, supervised data collection under an approved protocol. Compare a threshold baseline and simple classifier on correctly aligned data. Implement incident-specific push and test cancellation suppression. |
| Evaluation and iteration | Test with 10–15 users. Measure task success, time, errors, SUS and interview themes. Record false alarms, missed events and alert latency separately on the later device build. Fix the highest-impact issues and re-test. |

Future development should use short Git-tracked increments with biweekly demonstrations. Record Jira team and instructor access when granted. The recording guide outlines the deferred demo video.

## 8. Conclusion

FallGuard demonstrates a complete local interaction from replay to saved caregiver response, including a separate false-alarm path. The watch and phone designs carry the same decisions into the intended devices: a tactile cancellation option for the wearer, and an escalation notice that takes the caregiver to the right incident. The next phase tests those assumptions with users and validates delivery, timing and sensing.

## References

- Benyon, D. (2019). *Designing User Experience: A Guide to HCI, UX and Interaction Design*, 4th ed. Pearson. [Publisher entry](https://www.pearson.com/en-gb/subject-catalog/p/Benyon-Designing-User-Experience-A-guide-to-HCI-UX-and-interaction-design-4th-Edition/P200000003706)
- Dix, A., Finlay, J., Abowd, G. D., and Beale, R. (2004). *Human–Computer Interaction*, 3rd ed. Pearson. [Publisher entry](https://www.pearson.com/en-gb/subject-catalog/p/Dix-Human-Computer-Interaction-3rd-Edition/P200000008804/9780130461094)
- Nielsen, J. (1994). *Usability Engineering*. Morgan Kaufmann. [Ten usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)
- Brooke, J. (1996). SUS: A quick and dirty usability scale. In *Usability Evaluation in Industry*.
- W3C (2024). [Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/).
- Sucerquia, A., López, J. D., and Vargas-Bonilla, J. F. (2017). SisFall: A Fall and Movement Dataset. *Sensors*, 17(1), 198. [Original dataset paper](https://doi.org/10.3390/s17010198).
