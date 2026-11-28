# FallGuard — Traceability matrix

**Edition:** 28 November 2026

The workbook connects scenario-based user needs to stories, requirements, interactions and test evidence. Refer to the Design Rationale appendices for empathy maps, personas, journeys and task analyses. The use-case table covers UC-01 through UC-15.

## Use-case traceability

| Use case | Scenario | User stories | Requirements | Need or task | Flow or wireframe | Checks | Evidence or next step |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UC-01 | Check monitoring or device status | US-01, US-08, US-15, US-16 | FR-01, FR-03 | Margaret and David need a quick check | WF-D1 / WF-D4 | DC-01, DC-02 | Normal monitoring and simulated device metrics rendered. |
| UC-02 | Open caregiver dashboard | US-16 | FR-10 | David checks between tasks | WF-D4 | DC-02 | Dashboard rendered. |
| UC-03 | Open the simulator | US-22 | FR-02, FR-09 | Operator needs a repeatable input sequence | UF-D1 / WF-D7 | DC-03 | Simulator returned 30 inputs. |
| UC-04 | Start replay | US-22 | FR-02, FR-09 | Operator needs an observable trigger | UF-D1 / WF-D7 | DC-03 | Replay staged an incident. |
| UC-05 | Process replay and show possible fall | US-02, US-22 | FR-04, FR-17 | Margaret needs readable alert feedback | UF-D1 / WF-D2 | DC-03 | Monitoring opened with the possible-fall countdown. |
| UC-06 | Show the countdown | US-03 | FR-05 | Margaret needs time to cancel | UF-D2 / WF-D2 | DC-04 | Status exposed COUNTDOWN. |
| UC-07 | Cancel a false alarm | US-03 | FR-05 | HTA-M-2.2: cancel and recognise feedback | UF-D2 / WF-D2 | DC-05, DC-14 | Cancellation worked within the interval. A late request before polling was accepted. |
| UC-08 | Confirm a desktop emergency | US-04, US-07 | FR-06 | HTA-M-2.3: confirm deliberately | UF-D2 / WF-D3 | DC-11, D-W3 | API set ALERTED. Participant walkthrough is planned. |
| UC-09 | View the active in-app alert | US-09 | FR-10 | David needs a clear next action | UF-D3 / WF-D5 | DC-06 | Alert exposed on status poll and caregiver action visible. |
| UC-10 | Review and acknowledge the alert | US-10, US-11, US-12 | FR-11, FR-12, FR-13, FR-14 | David needs incident details and persistent acknowledgement | UF-D3 / WF-D5 | DC-07 | Acknowledgement and optional note were saved. |
| UC-11 | Escalate after countdown expiry | US-17 | FR-07 | HTA-M-2.4: no cancellation action | Countdown → Alerted | DC-06, DC-14 | Expiry on next status poll verified; deadline gap reproduced. |
| UC-12 | Review incident history | US-13, US-14 | FR-15, FR-16 | David needs to check prior outcomes and handoff | UF-D3 / WF-D6 | DC-08, DC-10, DC-13 | Both outcomes visible. Cancellation filter and persistence checked. |
| UC-13 | View simulation information | US-23 | FR-18 | Viewer needs context for replay and model output | WF-D8 | DC-09 | About disclosed unvalidated classifier. |
| UC-14 | Handle duplicate input or service failure | US-18, US-19 | FR-08, FR-19 | User needs recovery guidance | UF-D4 | DC-04, DC-12, DC-15; API suite | HTTP 409 and 422 observed. Caregiver offline message verified. |
| UC-15 | Receive phone notification and open incident | US-21 | FR-20 | David may be away from the caregiver view | UF-W4 / UF-W5 | MN-01–MN-03 | Notification specified. Static storyboard shows the incident; live-destination and delivery tests are planned. |

## Watch and mobile concept checks

| Interaction | Trace | Expected behaviour | Method and evidence |
| --- | --- | --- | --- |
| Watch countdown | UF-W2 / W-01 | Notice state via readable timer and proposed vibration. | Static design inspection. Test cue recognition and legibility with wearers. |
| Watch cancellation | FR-05 / W-02 / WD-01 | Press the raised button once and return to clock. | Inspect visual cue; test force, reach and action feedback on hardware. |
| Mobile notification | FR-20 / UC-15 / MN-01 | Identify the alert and choose the corresponding incident. | Test wording and navigation using a staged mock notification. |
| Delivery after expiry | FR-20 / MN-02 | With the app closed, receive push for the relevant incident. | Verify on the later phone build, including incident linking and receipt timestamps. |
| Notification suppression | FR-05 / FR-20 / MN-03 | Cancel before expiry and suppress phone push. | Desktop DC-05 covers cancellation. Verify suppression and deadline in the later build. |
| Phone acknowledgement | FR-12 / M-02 | Acknowledge an incident and locate its history. | Inspect storyboard and later task completion. Desktop DC-07 covers stored receipt. |

## Non-functional coverage

| Requirements | Aspect | Evidence or planned check |
| --- | --- | --- |
| NFR-01, NFR-02 | Readable controls and colour-independent status | Inspect art and desktop feedback; AX-01 tests both. |
| NFR-03, NFR-04 | Plain language, focus, contrast and web access | Heuristic review; planned AX-01 with keyboard, zoom and assistive technology. |
| NFR-05, NFR-06 | Offline feedback and response confirmation | DC-15 offline, DC-05 cancel and DC-07 acknowledge. |
| NFR-07, NFR-08 | Local privacy and repeatable demo | Use staged participants and temporary SQLite. DC-03 exercises curated replay. |
| NFR-09, NFR-10 | Transparent scope and method separation | DC-09 and the test results, inspection and participant plan. |
| NFR-11 | Documentable event and delivery timing | DC-06 exercises expiry deliberately. MN-02 measures phone latency in a later build. |
| NFR-12 | Private mobile notification content | Generic lock-screen copy. Verify authorisation and incident detail access on the later build. |
