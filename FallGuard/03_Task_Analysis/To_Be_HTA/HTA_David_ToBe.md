# To-Be Hierarchical Task Analysis — David (Caregiver)
## Task: Monitor Margaret's safety using the FallGuard Caregiver Dashboard

**Status:** PROVISIONAL

---

## 0. Overall Goal: Confirm Margaret is safe and respond rapidly to genuine fall alerts

### 1. Passive monitoring (normal operation)
- 1.1 Open FallGuard Caregiver Dashboard on phone or browser
- 1.2 Check live monitoring status badge (green = NORMAL)
- 1.3 Check device battery level
- 1.4 Close app — no action required
- **Plan:** Optional daily glance; monitoring runs passively. David need not check if he has not received an alert.

### 2. Receive and assess a fall alert (ALERTED state)
- 2.1 Receive push notification on phone: "FallGuard: Fall alert from Margaret"
- 2.2 Open Caregiver Dashboard
- 2.3 Read alert card: predicted class, fall probability, timestamp, ground-truth label
- 2.4 Assess whether to respond
  - 2.4.1 Check if countdown is still running (Margaret may cancel herself)
  - 2.4.2 Check fall probability score
  - 2.4.3 Check ground-truth label (simulated; real: check sensor confidence)
- **Plan:** Do 2.1–2.3 in sequence. 2.4 is a cognitive decision before action.

### 3. Respond to alert
- 3.1 Call Margaret directly to check
  - 3.1.1 Margaret answers → alert is false alarm; acknowledge in app
  - 3.1.2 Margaret does not answer → escalate
- 3.2 Acknowledge alert in app (confirms David has seen it)
  - 3.2.1 Tap Acknowledge button
  - 3.2.2 Add a caregiver note (optional, e.g. "Called and confirmed OK")
- 3.3 Dispatch emergency services if required
- **Plan:** Do 3.1 first; use acknowledgement to close the alert loop regardless of outcome.

### 4. Review incident history
- 4.1 Open Incident History page in FallGuard
- 4.2 Filter by date or status
- 4.3 Check ground truth vs predicted columns to understand model accuracy
- 4.4 Export or screenshot for GP appointment
- **Plan:** Periodic (weekly or at medical appointments). Not triggered by alerts.

### 5. Configure monitoring preferences (future / out of scope for prototype)
- 5.1 Adjust alert sensitivity threshold
- 5.2 Set caregiver notification contacts
- 5.3 Schedule planned device charging windows (suppress alerts)

---

## Comparison with As-Is HTA

| Dimension | As-Is | To-Be |
|---|---|---|
| Detection trigger | Daily phone call (David) | Automatic sensor detection (passive) |
| Detection latency | 0 – 8 hours | < 60 seconds |
| False alarm handling | No mechanism | 30-second user cancellation window |
| Record keeping | Memory / anecdote | Persistent SQLite incident log |
| Alert mechanism | Missed call convention | Explicit push notification |
| David's cognitive load | Continuous background worry | Background peace; notified only on events |
| Verification | Margaret's voice (if she can answer) | Model confidence score + ground-truth label |

---

## Key HCI Improvements

- **Visibility of system status** (Nielsen #1): dashboard shows live status at a glance
- **User control and freedom** (Nielsen #3): Margaret can cancel false alarms herself
- **Error prevention** (Nielsen #5): 30-second countdown prevents alerts from trivial stumbles
- **Recognition over recall** (Nielsen #6): incident history is searchable, not held in memory
- **Help and documentation** (Nielsen #10): alerts include confidence scores and labels
