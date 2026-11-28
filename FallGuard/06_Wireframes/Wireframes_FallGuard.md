# FallGuard — Low-fidelity wireframes

**Edition:** 28 November 2026

The wireframes give the states in the alert model a visual form. The desktop views below describe the working simulation. The watch and phone sketches guide the intended device experience.

## Desktop layout inventory

| Screen | Main region | Primary task | Feedback |
|---|---|---|---|
| WF-D1 Monitoring normal | Status banner, device and battery details | Check that the local simulation is active | Readable normal-state message |
| WF-D2 Countdown | Possible-fall banner and time remaining | Select I’m OK, confirm emergency, or let the demo interval run | Immediate transition and incident outcome |
| WF-D3 Emergency confirmation | Confirmation prompt in alert view | Confirm or go back | Confirmed action creates an in-app alert |
| WF-D4 Caregiver normal | Device status, counts and history preview | Inspect current status and simulated battery | No active alert message |
| WF-D5 Caregiver active | Incident card with time and status, optional note and acknowledgement control | Review and acknowledge the incident | Saved acknowledgement and note |
| WF-D6 Incident History | Table and status or cancellation filters | Find a previous incident | Visible filtered results and saved outcome |
| WF-D7 Device Simulator | Replay controls and results log | Step through the curated inputs | Show demo classification or open monitoring on an incident |
| WF-D8 About | Project scope and design explanation | Understand how the demonstration works | Clear limit on classifier interpretation |

## Intended watch and phone sketches

```text
WATCH CLOCK        WATCH POSSIBLE FALL
┌────────────┐     ┌───────────────────┐
│   10:41    │     │ Possible fall     │
│   Date     │     │       10 s        │
└────────────┘     │ I’m OK → button   │▐
                   └───────────────────┘
```

The raised side button is a physical control. A press during the interval returns to the clock and suppresses phone push. Vibration is an intended cue. The displayed ten seconds matches the desktop illustration; hardware timing needs evaluation.

```text
PHONE NOTIFICATION            PHONE INCIDENT
┌──────────────────────┐      ┌────────────────────────┐
│ FallGuard            │      │ Possible fall          │
│ Possible fall        │      │ Time · Active          │
│ Open to review       │ ──►  │ [ Acknowledge ]        │
└──────────────────────┘      │ Watch status · History │
                              └────────────────────────┘
```

The private lock-screen message opens the specific incident after escalation. Acknowledgement updates the visible state and recent history. The high-fidelity Figma file contains the four device states; the notification entry point is documented in the concept specification.

## Planned low-fidelity review

Walk representative wearers and caregivers through the sketches before wiring interactive transitions. Ask what they would do without naming the action. Observe missed cues, mistaken cancellation and confusion about what acknowledgement means.
