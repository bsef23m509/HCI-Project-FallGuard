# FallGuard — Project delivery summary

**Edition:** 28 November 2026

## Working demonstration

The local Streamlit application stages a possible fall from SisFall-derived inputs. It demonstrates countdown, false-alarm cancellation, confirmed or expiry-driven escalation, caregiver acknowledgement and incident history. FastAPI computes desktop expiry on status polling. SQLite stores incident outcomes and notes. The classifier is an unvalidated demo trigger.

## Intended devices

The watch concept shows a normal clock and a possible-fall state, with vibration, a readable countdown and one tactile cancellation action. The mobile concept uses a notification after escalation to open the correct incident, followed by acknowledgement and history. The [four-state Figma storyboard](https://www.figma.com/design/lB5Bhsu7uRiuXY0BfwVERg/FallGuard-HCI-Prototype?node-id=17-2) is static. Physical sensing, interactive Figma transitions and live phone delivery are future work.

## Evidence and project chronology

| Record | What it shows |
|---|---|
| Git · 16 November 2026 | Initial implementation and early documentation commits. |
| Git · 28 November 2026 | Refined design and submission materials, Jira reconciliation and the separate minimalist presentation. |
| Desktop validation · 28 November 2026 | 11 passing API tests and 15 targeted desktop checks. DC-14 exposed a late-cancellation timing gap. |
| [Jira milestone view](https://fall-detection-hci.atlassian.net/issues/?jql=project%20%3D%20SCRUM%20AND%20labels%20%3D%20fallguard-milestone%20ORDER%20BY%20key%20ASC) | HCI milestones and an open submission handoff. Team and instructor access are outside the verified local records. |
| Evaluation instruments | Discovery interviews for 8–10 users are planned separately from usability testing with 10–15 users. |

## Follow-up

1. Gather contextual evidence and use it to refine the design artefacts.
2. Review low-fidelity designs, wire the high-fidelity prototype and test the device transitions.
3. Enforce the desktop deadline before cancellation, then re-test the expiry edge case.
4. Build and evaluate supervised sensing and mobile delivery. Record accuracy, false alarms and latency with a separate protocol.
5. Run participant evaluation, prioritise the top problems, and re-test the affected tasks.
6. Record and caption the demonstration video when the deferred recording is scheduled.
