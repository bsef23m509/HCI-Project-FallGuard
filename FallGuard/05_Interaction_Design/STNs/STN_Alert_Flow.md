# FallGuard — State transition network

The network formalises the user flows before wireframing. Desktop interface states and stored incident states are distinguished to make testing precise.

## Desktop simulation

| From | Trigger or guard | To | Feedback and persistence |
|---|---|---|---|
| Normal | Replay input crosses the existing demo threshold | Countdown | Banner and time remaining appear. Stored incident is DETECTED. |
| Countdown | I’m OK is selected while the incident can be cancelled | Normal / Cancelled | The wearer returns to normal. History records CANCELLED. |
| Countdown | Get Help Now is selected | Confirmation | The wearer is asked to confirm a simulated emergency. |
| Confirmation | Back or dismiss | Countdown | The pending action closes and the countdown continues. |
| Confirmation | Confirm emergency | Alerted | API records confirmation time and sets incident to ALERTED. |
| Countdown | A status poll occurs after 10 seconds | Alerted | The caregiver sees a simulated in-app alert. |
| Alerted | Caregiver selects Acknowledge with an optional note | Acknowledged | History records ACKNOWLEDGED and the note. |
| Countdown | Replay is attempted while countdown is active | Countdown | API responds with HTTP 409 and refuses the new replay. |
| Any | Invalid replay input or service unavailable | Current incident retained | Return validation or offline feedback before retrying. |

A direct cancellation arriving after expiry but before the first expiry poll can currently be accepted. Treat this as a desktop timing limitation. A reliable implementation must enforce the deadline when handling cancellation and process escalation independently of screen polling. No caregiver-response timeout is wired into the demo.

## Intended watch and phone

| From | Event | To | Feedback and delivery |
|---|---|---|---|
| Clock | Sensor workflow flags a possible fall | Watch countdown | Vibration and a high-contrast status and timer draw attention. |
| Watch countdown | One press of the physical side button before expiry | Clock / Cancelled | Clock returns and mobile push is suppressed. |
| Watch countdown | The interval expires | Active caregiver incident | The intended phone notification can arrive with the caregiver view closed. |
| Notification | The caregiver taps it | Relevant active incident | The phone opens the matching incident. |
| Active incident | Acknowledge | Acknowledged | Show receipt and preserve the history entry. |
| Active incident | Notification is disabled or unavailable | Active incident | The caregiver can still find it when opening the phone view. |

The Figma file shows the four device states as a static storyboard. The notification is specified in the design. Clickable transitions, delivery and physical timing belong to the next design and implementation steps.
