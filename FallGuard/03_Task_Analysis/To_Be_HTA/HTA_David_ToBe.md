# To-Be Hierarchical Task Analysis — David (Caregiver)
## Task: Monitor Margaret's safety using the FallGuard Caregiver Dashboard

**Status:** Scenario-based design. The mobile notification is proposed. The Streamlit browser demo shows the simulated alert on the dashboard.

---

## 0. Overall Goal: Notice a possible fall, establish what happened, and record the response

### 1. Passive monitoring (normal operation)
- 1.1 Open FallGuard Caregiver Dashboard on phone or browser
- 1.2 Check live monitoring status badge (green = NORMAL)
- 1.3 Check device battery level
- 1.4 Close app — no action required
- **Plan:** Optional daily glance; monitoring runs passively. David need not check if he has not received an alert.

### 2. Receive and assess a fall alert (ALERTED state)
- 2.1 Notice the proposed phone notification after the alert escalates, even when the caregiver view is closed
- 2.2 Tap the notification to open the relevant active alert. In the browser demo, open the Caregiver Dashboard.
- 2.3 Read alert card: alert status, timestamp and device status
- 2.4 Assess whether to respond
  - 2.4.1 Check when the alert was raised
  - 2.4.2 Read the possible-fall status and device details
  - 2.4.3 Check whether the alert is awaiting acknowledgement
- **Plan:** Do 2.1–2.3 in sequence. 2.4 is a cognitive decision before action.

### 3. Respond to alert
- 3.1 Call Margaret directly to check
  - 3.1.1 Margaret answers → establish what happened and record the outcome in an optional note
  - 3.1.2 Margaret does not answer → decide on follow-up based on the situation
- 3.2 Acknowledge alert in app (confirms David has seen it)
  - 3.2.1 Enter an optional caregiver note (e.g. "Called and confirmed OK")
  - 3.2.2 Select Acknowledge and check that the incident status updates
- 3.3 Dispatch emergency services if required
- **Plan:** Do 3.1 first; use acknowledgement to record that David has seen the alert. The note can record any follow-up.

### 4. Review incident history
- 4.1 Open Incident History page in FallGuard
- 4.2 Filter by status or cancellation flag
- 4.3 Check whether the incident was acknowledged or cancelled
- 4.4 Review any saved caregiver note
- **Plan:** Review periodically or when following up on an incident.

### 5. Configure monitoring preferences (future / out of scope for prototype)
- 5.1 Adjust alert sensitivity threshold
- 5.2 Set caregiver notification contacts
- 5.3 Schedule planned device charging windows (suppress alerts)

---

## Comparison with As-Is HTA

| Dimension | As-Is | To-Be |
|---|---|---|
| Detection trigger | Daily phone call (David) | Proposed watch sensing. The browser demo uses replayed input. |
| Detection latency | Depends on manual check-in | The demo uses a 10-second cancellation window before escalation |
| False alarm handling | No mechanism | 10-second demo cancellation window |
| Record keeping | Memory / anecdote | Persistent SQLite incident log |
| Alert mechanism | Missed call convention | Proposed phone push notification on escalation. The browser demo shows an in-app alert. |
| David's cognitive load | Continuous background worry | A notification draws attention to an escalated alert |
| Verification | Margaret's voice (if she can answer) | Alert status and caregiver note |

---

## Key HCI Improvements

- **Visibility of system status** (Nielsen #1): dashboard shows live status at a glance
- **User control and freedom** (Nielsen #3): Margaret can cancel false alarms herself
- **Error prevention** (Nielsen #5): 10-second demo countdown prevents alerts from trivial stumbles
- **Recognition over recall** (Nielsen #6): incident history can be filtered by status or cancellation
- **Help and documentation** (Nielsen #10): the alert gives a time, status and visible next action
