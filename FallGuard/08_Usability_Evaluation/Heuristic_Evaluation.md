# FallGuard — Heuristic design inspection

**Edition:** 28 November 2026

This expert-style inspection used Nielsen’s heuristics to review the desktop simulation and device storyboard. It examines design and behaviour; participant measures belong to the later usability study.

| Heuristic | Observation | Design response or follow-up |
|---|---|---|
| Visibility of system status | Desktop and watch designs show the possible fall and countdown. Browser escalation is exposed on a status poll. | Make the next state explicit. A deployed service should enforce the alert deadline independently of polling. |
| Match with the real world | The watch says “Possible fall” and “I’m OK.” Technical score labels still appear in parts of the desktop demo. | The score is an uncalibrated demo output. Prefer time and incident status in the intended caregiver interface. |
| User control and freedom | Desktop cancellation returns to normal. The watch has one proposed tactile action. | Test whether wearers notice the cue, find the button and understand that cancellation succeeded. |
| Consistency and standards | Caregiver acknowledgement records receipt on both designs. Browser labels refer to simulated events. | Align language and outcomes across desktop, phone and watch. |
| Error prevention | The desktop uses a two-step emergency confirmation and refuses duplicate replay during countdown. | Enforce the deadline at the cancellation endpoint and add regression coverage for a late request. |
| Recognition rather than recall | Event time, action and record are visible in the caregiver interface. | Use incident-specific navigation from the intended phone notification. |
| Flexibility and efficiency | The simulator offers a curated sequence and optional auto-run. The intended phone flow starts on a notification. | Keep the incident available when notifications are disabled. |
| Aesthetic and minimalist design | Two watch states and one primary cancellation control reduce competing actions. | Keep device details and history below the active phone alert. |
| Error recovery | The caregiver page gives an offline message. The API rejects malformed inputs and conflicting replay. | Verify accessible error announcements and recovery on more browsers. |
| Help and documentation | The About page explains simulation scope and the user manual gives the replay and response steps. | Describe physical watch and notification expectations alongside the demo steps. |

## Accessibility and re-test

The assets use large type, text with colour and icon cues, and a prominent primary action. The prior artwork check found the selected watch text/background combinations between 9.1:1 and 17.9:1. This is a check of those design colours. The next inspection should verify keyboard focus, screen-reader announcements, zoom and mobile reflow on the implemented interfaces. Evaluate the physical button and vibration with representative wearers.
