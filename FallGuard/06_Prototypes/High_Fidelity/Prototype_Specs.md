# FallGuard — High-fidelity prototype specification

## Design outputs

| Output | What it shows | How to use it |
|---|---|---|
| Watch clock and possible-fall screens | Large time, high-contrast countdown, vibration cue, and one raised physical side button | Inspect the watch states and discuss the cancellation action. |
| Phone active and acknowledged screens | Incident time and status, acknowledgement first, device status and history below | Inspect the information order and the change after acknowledgement. |
| Notification entry point | “FallGuard · Possible fall” after escalation, with a tap target that opens the incident | Walk through the proposed step using a mock notification. |
| Desktop Streamlit application | Replay, monitor, cancel or confirm, open caregiver alert, acknowledge and inspect history | Run the local app for the executable flow. |

[Open the four-state storyboard in Figma](https://www.figma.com/design/lB5Bhsu7uRiuXY0BfwVERg/FallGuard-HCI-Prototype?node-id=17-2). The imported screens are static. Prototype wiring will connect the alert trigger, cancellation to the clock, expiry to the phone incident and acknowledgement. Real push delivery is part of the intended mobile implementation.

## Interaction and accessibility choices

Show a readable countdown during a possible fall and keep the physical cancellation cue visible. The intended watch uses automatic escalation and one button. The browser demo adds a two-step emergency confirmation for demonstration. On the phone, lead with the active incident and acknowledgement; place anything secondary below it. Include a visible title or status alongside colour, and plan readability, target-size and keyboard checks for the applicable views.

## Acceptance

Inspect all four designed states and the notification wording. Use the browser to demonstrate the local timer and stored incident outcomes. Use a later clickable Figma prototype to verify navigation, and a physical watch and mobile build to measure cue recognition, cancellation, delivery and incident linking.
