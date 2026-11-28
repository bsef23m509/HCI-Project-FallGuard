# FallGuard — Test plan

**Edition:** 28 November 2026

## Desktop simulation

Use the bundled demo model, curated replay, FastAPI test client, Streamlit AppTest and a temporary SQLite file. Run the 11 existing API tests. Run DC-01 through DC-15 from the test cases, with no changes to the main demonstration database. Check the core cancellation and acknowledgement paths, failure feedback and database persistence.

Verify the distinction between UI Countdown and stored DETECTED, between emergency confirmation and ALERTED, and between an in-app alert and live device notification. For the expiry test, set an incident timestamp beyond the 10-second interval, then poll status. Separately test a late direct cancellation request before that poll. Record any difference from the intended deadline rule.

## Watch, phone and later hardware checks

| ID | Interface and activity | Expected evidence |
|---|---|---|
| MN-01 | Show a mock phone notification after a staged watch expiry | The caregiver recognises the notification and locates the related incident. Record comprehension and navigation. |
| MN-02 | In a later mobile build, let a staged alert expire with the caregiver view closed | One phone notification arrives and opens the matching incident. Record event and receipt timestamps separately. |
| MN-03 | In a later mobile build, cancel within the watch countdown | Return to the clock and suppress caregiver push. Verify the incident record. |
| WD-01 | Review watch instructions and later test the physical button | Record legibility, vibration recognition, reach, force, errors and time to cancel. |
| AX-01 | Check implemented web and mobile interfaces with keyboard, screen reader, zoom and narrow viewport | Status and actions remain perceivable and operable. Document individual WCAG criteria and limitations. |
| HW-01 | Test sensing after hardware and data governance approval | Compare a threshold baseline and a simple classifier on correctly aligned data. Report false alarms, misses, precision/recall and latency using a defined protocol. |

Inspect the static Figma storyboard by showing successive states; wire and verify the interactive transitions before treating them as executable. A stopwatch on the desktop demo measures the local interaction only. A production evaluation needs separate timestamps for sensor event, detection, escalation and device receipt, including failed delivery.

## Evidence and regression

Record expected behaviour, observed result and the environment in Test Results. Re-run the API suite and affected workflow checks after any fix. For participant testing, use the usability evaluation plan. Participant task measures, SUS and interview themes belong in the evaluation synthesis worksheet.
