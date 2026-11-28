# To-Be Journey Map — David (Caregiver)
## Scenario: David receives and responds to a FallGuard fall alert

**Status:** PROVISIONAL

---

## Journey Stages

| Stage | 1. Normal workday | 2. Alert notification | 3. Opens app | 4. Assesses incident | 5. Responds | 6. Closes the loop |
|---|---|---|---|---|---|---|
| **Action** | David at work; dashboard shows green "All is well" if he checks | Proposed phone notification appears after escalation: “FallGuard · Possible fall” | Taps the notification to open the relevant incident | Reads alert card: incident time, alert status and device battery | Calls Margaret; she answers — she tripped but is fine | Acknowledges alert in app with note "Called, confirmed false alarm" |
| **Goal** | Work without background anxiety | Assess severity of alert quickly | See full context immediately | Make informed decision about response | Confirm Margaret's status | Complete the safety loop; record the event |
| **Thoughts** | "I know she's being watched. I can focus on my work." | "It's FallGuard. Fall probability 0.73 — sounds real." | "Alert at 14:32. She's been alone for 30 minutes since." | "High fall prob but she cancelled the countdown herself. I'll call." | "She's fine. That's a false alarm — model caught a stumble." | "Done. The log has everything if we need it for the GP." |
| **Emotions** | Calm, focused | Alert but not panicked (notification has context) | Purposeful, information-seeking | Analytical, cautious | Relief | Closure, satisfied the system worked |
| **Pain Points** | None — passive monitoring provides baseline reassurance | Notification may arrive during a meeting | — | A possible-fall alert requires the caregiver to assess what happened | — | Taking 30 seconds to acknowledge feels worthwhile |
| **Design responses** | Green status visible at a glance on dashboard | Notification includes fall probability to aid triage | Dashboard shows all context on one screen | Display the event time and alert status so the caregiver can decide what to do next | In-app call link (future feature) | Acknowledge button with optional note field |
| **Opportunities fulfilled** | Removes need for rigid call schedule | First-class notification replaces missed-call convention | Caregiver dashboard provides full incident context | Model metrics displayed honestly — David knows a 0.73 is not 100% certain | Rapid response without leaving a meeting room | Persistent log supports GP, care planning, and legal documentation |

---

## Emotional Curve

```
Emotion (high = positive, low = negative)

  +3  |  Calm, productive
  +2  |
  +1  |
   0  |                 Alert (not panic)
  -1  |                              Concern
   0  |                                        Analytical
  +2  |                                                     Relief
  +3  |                                                              Closure
       Stage:  1              2              3         4         5         6
```

---

## Key Improvements Over As-Is

| Pain point (As-Is) | FallGuard solution |
|---|---|
| Alert = missed phone call (unreliable signal) | Proposed phone notification opens the relevant incident |
| Detection delay up to 8 hours | < 60-second detection and notification |
| No context when escalating | Dashboard shows fall probability, timestamp, battery |
| No record of events | Persistent SQLite incident log with all fields |
| Continuous background anxiety at work | Passive monitoring; notified only when needed |
| Post-fall care decisions rely on memory | Downloadable incident history for GP appointments |

The phone notification is part of the target mobile experience. In the browser demo, David sees the simulated incident by opening the caregiver dashboard.
