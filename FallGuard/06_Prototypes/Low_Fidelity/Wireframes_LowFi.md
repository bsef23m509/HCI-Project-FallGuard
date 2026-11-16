# FallGuard — Low-Fidelity Wireframes

**Document:** WF-LOFI-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Date:** November 2026  
**Method:** ASCII wireframes derived from To-Be HTAs, STNs, and user stories.  
**Tool note:** These wireframes represent structural layout and interaction logic. Colour, typography, and spacing are specified in the High-Fidelity Prototype Specs and Design System documents.

---

## Screen 1 — Monitoring Home: Normal State

**Description:** The elderly user's primary view. Shown when no fall has been detected. Must communicate safety reassurance at a glance with minimal cognitive load.

```
╔══════════════════════════════════════════════════╗
║  🛡️  FallGuard — Your Safety Monitor            ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  ┌────────────────────────────────────────────┐  ║
║  │  ✓  ALL IS WELL                           │  ║
║  │                                            │  ║
║  │  Monitoring is active.                     │  ║
║  │  No fall has been detected.                │  ║
║  └────────────────────────────────────────────┘  ║
║           [GREEN BACKGROUND, LARGE TEXT]         ║
║                                                  ║
║  ┌──────────┐  ┌──────────┐  ┌──────────┐       ║
║  │Monitoring│  │ Battery  │  │  Last    │       ║
║  │ Active  ✓│  │  85%  🔋 │  │ Reading  │       ║
║  │          │  │(simulated)│  │   —      │       ║
║  └──────────┘  └──────────┘  └──────────┘       ║
║           [METRIC CARDS, BORDERED]               ║
║                                                  ║
║  ─────────────────────────────────────────────  ║
║  ℹ To trigger an alert, go to Device Simulator  ║
║    in the sidebar.                               ║
╚══════════════════════════════════════════════════╝
```

**Annotations:**
- **A1 — Status Banner:** Full-width, green background (#1a7a3f), white text. Heading ~40px. Must dominate the screen. Role="status", aria-live="polite".
- **A2 — Metric Cards:** Three cards showing monitoring status, battery, last reading. Each has a border. Text ~16px.
- **A3 — Sidebar:** Page navigation visible in sidebar (not shown here). Current page highlighted.
- **A4 — Hint text:** Small caption pointing user to Device Simulator for demo.

**Accessibility considerations:**
- Status communicated by colour + icon + text (not colour alone — WCAG 1.4.1).
- Text contrast ≥ 4.5:1 on green background.
- No interactive elements needed in NORMAL state.

**Interactions:** None in this state. Page auto-refreshes every 1 second (fragment-based, no full reload).

---

## Screen 2 — Monitoring: Countdown (Unusual Movement Detected)

**Description:** Shown when a fall is predicted and the 10-second cancellation window is active. High urgency — must be unmissable but not panic-inducing.

```
╔══════════════════════════════════════════════════╗
║  🛡️  FallGuard — Your Safety Monitor            ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  ┌────────────────────────────────────────────┐  ║
║  │  ⚠  UNUSUAL MOVEMENT DETECTED             │  ║
║  │                                            │  ║
║  │  Your carer will be notified in            │  ║
║  │  7 seconds unless you cancel.              │  ║
║  └────────────────────────────────────────────┘  ║
║           [AMBER BACKGROUND, LARGE TEXT]         ║
║                                                  ║
║  ████████████████████░░░░░░░  Time remaining: 7s ║
║           [PROGRESS BAR, FILLING RIGHT-TO-LEFT]  ║
║                                                  ║
║  ┌──────────────────┐  ┌──────────────────────┐ ║
║  │ ✓  I'm OK        │  │ 🚨  Get Help Now      │ ║
║  │  Cancel Alert    │  │                      │ ║
║  │  [GREEN BUTTON]  │  │  [RED BUTTON]        │ ║
║  └──────────────────┘  └──────────────────────┘ ║
║           [LARGE BUTTONS, MIN 56px HEIGHT]       ║
║                                                  ║
║  ┌──────────┐  ┌──────────┐  ┌──────────┐       ║
║  │ Countdown│  │ Battery  │  │ Predicted │       ║
║  │ Active  ⚠│  │  85%  🔋 │  │  Fall    │       ║
║  └──────────┘  └──────────┘  └──────────┘       ║
╚══════════════════════════════════════════════════╝
```

**Annotations:**
- **B1 — Status Banner:** Amber background (#b35a00), white text. Role="alert", aria-live="assertive".
- **B2 — Countdown Bar:** Visual progress bar showing seconds remaining. Updates every second. Text label included for screen reader support.
- **B3 — Cancel Button:** Large green button. Single click initiates cancellation. High contrast.
- **B4 — Get Help Button:** Large red button. Initiates two-step confirmation (see Screen 4). Must not be inadvertently triggered.
- **B5 — Metric cards:** Updated to show Countdown state.

**Accessibility considerations:**
- Amber banner uses aria-live="assertive" to announce immediately to screen reader.
- Both buttons ≥ 56px height, ≥ 48px touch target.
- Countdown narrated by screen reader as it changes.

**Interactions:** Auto-countdown. Cancel or Get Help buttons. After 10s with no action, escalates to ALERTED (Screen 3).

---

## Screen 3 — Monitoring: Alert Sent

**Description:** Shown after countdown expires or user confirms emergency. Alert has been sent to caregiver (simulated). User is waiting for caregiver response.

```
╔══════════════════════════════════════════════════╗
║  🛡️  FallGuard — Your Safety Monitor            ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  ┌────────────────────────────────────────────┐  ║
║  │  🚨  ALERT SENT TO YOUR CARER              │  ║
║  │                                            │  ║
║  │  Help is on the way.                       │  ║
║  │  Your carer has been notified (simulated). │  ║
║  └────────────────────────────────────────────┘  ║
║           [RED BACKGROUND, LARGE TEXT]           ║
║                                                  ║
║  ┌────────────────────────────────────────────┐  ║
║  │  ℹ  Your carer has been notified.          │  ║
║  │     If this was a false alarm, ask your    │  ║
║  │     carer to cancel it on their screen.    │  ║
║  └────────────────────────────────────────────┘  ║
║           [INFO BOX]                             ║
║                                                  ║
║  ┌──────────┐  ┌──────────┐  ┌──────────┐       ║
║  │  ALERTED │  │ Battery  │  │  Fall    │       ║
║  │  🚨      │  │  85%  🔋 │  │ Predicted│       ║
║  └──────────┘  └──────────┘  └──────────┘       ║
╚══════════════════════════════════════════════════╝
```

**Annotations:**
- **C1 — Status Banner:** Red background (#b30000), white text. No action buttons (user cannot cancel once alert has been sent).
- **C2 — Guidance Text:** Plain-language explanation of next steps. Removes anxiety by giving the user something to expect.
- **C3 — Metric Cards:** Show ALERTED status.

**Accessibility considerations:**
- No action required from user in this state.
- Clear next-step instruction reduces cognitive load.

---

## Screen 4 — Monitoring: Two-Step Emergency Confirmation Dialog

**Description:** Shown after user clicks "Get Help Now". Second confirmation step prevents accidental emergency alerts.

```
╔══════════════════════════════════════════════════╗
║  🛡️  FallGuard — Your Safety Monitor            ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  ┌────────────────────────────────────────────┐  ║
║  │  ⚠  UNUSUAL MOVEMENT DETECTED             │  ║
║  │  Countdown active...                       │  ║
║  └────────────────────────────────────────────┘  ║
║                                                  ║
║  ┌────────────────────────────────────────────┐  ║
║  │  ⚠  Are you sure?                         │  ║
║  │                                            │  ║
║  │  This will immediately notify your carer.  │  ║
║  └────────────────────────────────────────────┘  ║
║           [WARNING BOX]                          ║
║                                                  ║
║  ┌──────────────────────┐  ┌────────────────┐    ║
║  │ ✓ Yes — notify carer │  │ ← No, go back  │    ║
║  │  [PRIMARY BUTTON]    │  │  [SECONDARY]   │    ║
║  └──────────────────────┘  └────────────────┘    ║
║                                                  ║
╚══════════════════════════════════════════════════╝
```

**Annotations:**
- **D1 — Warning Box:** Explains the consequence clearly before action.
- **D2 — Confirm Button:** Primary styled, sends the emergency alert immediately.
- **D3 — Cancel Button:** Secondary styled, returns to countdown state without sending alert.

**Interaction rationale:** Two-step prevents accidental sends (addresses Heuristic H5 — Error Prevention, severity 3).

---

## Screen 5 — Caregiver Dashboard: Normal State

**Description:** David's default view when everything is normal. Passive monitoring — he checks in briefly.

```
╔══════════════════════════════════════════════════╗
║  📊  Caregiver Dashboard                         ║
║  Monitoring: Margaret Wilson · WristGuard Sim    ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  ┌────────────┐ ┌────────────┐ ┌────────────┐   ║
║  │  Status    │ │  Active    │ │  Total     │   ║
║  │  NORMAL ✓  │ │  Alerts: 0 │ │  Incidents │   ║
║  │            │ │            │ │     3      │   ║
║  └────────────┘ └────────────┘ └────────────┘   ║
║  ┌────────────┐                                  ║
║  │  Battery   │                                  ║
║  │  85% 🔋    │                                  ║
║  └────────────┘                                  ║
║           [KPI CARDS, 4-COLUMN ROW]              ║
║                                                  ║
║  ─────────────────────────────────────────────  ║
║  ✓  No active alerts                             ║
║     Everything is normal.                        ║
║                                                  ║
║  ─────────────────────────────────────────────  ║
║  🕐 Recent Incidents                             ║
║  ┌──────┬─────────────┬──────────┬────────────┐  ║
║  │  ID  │    Time     │ Status   │ Carer Note │  ║
║  ├──────┼─────────────┼──────────┼────────────┤  ║
║  │   3  │ 14:22:01   │ ✓ CANCEL │ False alarm│  ║
║  │   2  │ 14:15:33   │ 🚨 ACKED │ Called ok  │  ║
║  └──────┴─────────────┴──────────┴────────────┘  ║
╚══════════════════════════════════════════════════╝
```

**Annotations:**
- **E1 — KPI Row:** Four bordered metric cards. Auto-refreshes every 5 seconds.
- **E2 — Normal State Confirmation:** Plain text message that nothing requires attention.
- **E3 — Recent Incidents Table:** Last 10 incidents in compact form. Links to Incident History for full view.

---

## Screen 6 — Caregiver Dashboard: Active Alert Card

**Description:** Shown when Margaret's alert is active. The alert card dominates the screen. David must acknowledge or take action.

```
╔══════════════════════════════════════════════════╗
║  📊  Caregiver Dashboard                         ║
║  Monitoring: Margaret Wilson · WristGuard Sim    ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  ┌────────────┐ ┌────────────┐ ┌────────────┐   ║
║  │  Status    │ │  Active    │ │  Battery   │   ║
║  │ ALERTED 🚨 │ │  Alerts: 1 │ │   85% 🔋   │   ║
║  └────────────┘ └────────────┘ └────────────┘   ║
║                                                  ║
║  ╔════════════════════════════════════════════╗  ║
║  ║  🚨  FALL ALERT — Incident #7              ║  ║
║  ║                                            ║  ║
║  ║  Detected: 14:35:12                        ║  ║
║  ║  Fall probability: 87.3%                   ║  ║
║  ║  Battery: 85% (simulated)                  ║  ║
║  ║                                            ║  ║
║  ║  Add a note (optional):                    ║  ║
║  ║  ┌──────────────────────────────────────┐  ║  ║
║  ║  │ e.g. Called — she is fine            │  ║  ║
║  ║  └──────────────────────────────────────┘  ║  ║
║  ║                                            ║  ║
║  ║  ┌────────────────────────────────────┐    ║  ║
║  ║  │  ✓  Acknowledge Alert              │    ║  ║
║  ║  └────────────────────────────────────┘    ║  ║
║  ╚════════════════════════════════════════════╝  ║
╚══════════════════════════════════════════════════╝
```

**Annotations:**
- **F1 — Alert Card:** Red-bordered card. Only shown for ALERTED incidents. Collapses after acknowledgement.
- **F2 — Details:** Timestamp, fall probability (not ground truth), battery.
- **F3 — Note Input:** Optional free-text field. Saved on acknowledgement.
- **F4 — Acknowledge Button:** Full-width within card. Single click acknowledges and saves note.

---

## Screen 7 — Caregiver Dashboard: Post-Acknowledge Confirmation

**Description:** Shown immediately after David acknowledges an alert. Confirms the note was saved.

```
╔══════════════════════════════════════════════════╗
║  📊  Caregiver Dashboard                         ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  ┌────────────────────────────────────────────┐  ║
║  │  ✅  Incident #7 acknowledged.              │  ║
║  │  Note saved: "Called — she is fine"        │  ║
║  └────────────────────────────────────────────┘  ║
║           [GREEN SUCCESS MESSAGE]                ║
║                                                  ║
║  ─────────────────────────────────────────────  ║
║  Status has returned to: NORMAL                  ║
║                                                  ║
║  ✓  No active alerts                             ║
║     Everything is normal.                        ║
╚══════════════════════════════════════════════════╝
```

**Annotations:**
- **G1 — Success Confirmation:** Green box quoting back the saved note for immediate verification (addresses Heuristic H1 — Visibility of System Status).
- **G2 — Status Update:** Status returns to NORMAL if no other incidents are active.

---

## Screen 8 — Incident History Table

**Description:** Full history of all recorded incidents. Accessible from sidebar "Incident History" link.

```
╔══════════════════════════════════════════════════╗
║  🕐  Incident History                            ║
║  All incidents from this session                 ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  ▼ Filters                                       ║
║  Status: [All ▼]   False alarms: (•) All         ║
║                    ( ) FA only  ( ) True events  ║
║                                                  ║
║  ┌────┬──────┬──────────┬────────────┬────────┐  ║
║  │ ID │ Time │Predicted │Fall Prob.  │ Status │  ║
║  ├────┼──────┼──────────┼────────────┼────────┤  ║
║  │  7 │14:35 │   Fall   │ ████░  87% │🚨 ACKED│  ║
║  │  6 │14:22 │Non-fall  │ ░░░░░   8% │✓ NORM  │  ║
║  │  5 │14:15 │   Fall   │ ████░  73% │✗ CANCEL│  ║
║  │  4 │13:50 │   Fall   │ ████░  91% │🚨 ACKED│  ║
║  └────┴──────┴──────────┴────────────┴────────┘  ║
║                                                  ║
║  Total: 7  |  Alerted: 3  |  Cancelled: 2        ║
║                                                  ║
║  ─────────────────────────────────────────────  ║
║  ⚠ Model performance note [▼ expand]            ║
╚══════════════════════════════════════════════════╝
```

**Annotations:**
- **H1 — Filter Row:** Status multiselect and false alarm radio group. Collapsible expander.
- **H2 — Table:** Columns: ID, Time, Predicted class, Fall probability (progress bar column), Status (icon + text). No "Ground truth" column (removed per user requirement).
- **H3 — Summary Metrics:** KPI row above or below table.
- **H4 — Model Note:** Collapsible academic disclaimer about 55.1% accuracy.

---

## Screen 9 — Device Simulator: Step Interface

**Description:** The developer/demo interface for replaying SisFall test recordings. Not intended for real elderly users.

```
╔══════════════════════════════════════════════════╗
║  📡  Device Simulator                            ║
║  Replays SisFall test recordings (30-step demo)  ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  Step 8 / 30  ████████░░░░░░░░░░░░░░░░░░░░  27% ║
║                                                  ║
║  ┌────────────────────────────────────────────┐  ║
║  │  ✓  Non Fall · fall prob 0.093 · GT: Non   │  ║
║  └────────────────────────────────────────────┘  ║
║           [LAST RESULT — SUCCESS BOX]            ║
║                                                  ║
║  ┌─────────────┬──────────┬──────────┬───────┐   ║
║  │  Next: win  │  ► Step  │ ▶ Auto-  │  ↺    │   ║
║  │  idx 1234   │          │   run    │       │   ║
║  │  GT: Fall   │          │          │       │   ║
║  └─────────────┴──────────┴──────────┴───────┘   ║
║           [CONTROLS ROW: 4 COLUMNS]              ║
║                                                  ║
║  ─────────────────────────────────────────────  ║
║  Steps sent: 8 | Falls pred: 2 | Alerts: 1      ║
║  GT falls: 3                                     ║
║                                                  ║
║  ▌ Fall probability chart (bar chart)            ║
║  ▌▌  ▌▌▌  ▌▌  ▌  ▌▌▌  ▌  ▌▌▌▌                  ║
║  0   2   4   6   8   10  12                      ║
║                                                  ║
║  ▼ Step log (expandable)                         ║
║  ▼ Advanced — custom window index                ║
╚══════════════════════════════════════════════════╝
```

**Annotations:**
- **I1 — Progress Bar:** Shows step X of 30. Text label included.
- **I2 — Last Result:** Green (non-fall) or red (fall/incident) result box.
- **I3 — Controls:** Next-step info caption, Step button, Auto-run/Stop toggle, Reset button.
- **I4 — Metrics Row:** Shows running totals.
- **I5 — Chart:** Mini bar chart of fall probabilities per step.
- **I6 — Expandables:** Log table and advanced index input hidden by default.

---

## Screen 10 — About / Model Info Page

**Description:** Transparent explanation of the ML model and academic context.

```
╔══════════════════════════════════════════════════╗
║  ℹ  About FallGuard                              ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  ⚠  IMPORTANT — ACADEMIC PROTOTYPE               ║
║  This is NOT a certified medical device.         ║
║                                                  ║
║  ─────────────────────────────────────────────  ║
║  🧠  Model Information                           ║
║                                                  ║
║  ┌──────────┐ ┌──────────┐ ┌──────────┐         ║
║  │ Accuracy │ │ ROC-AUC  │ │  Fall    │         ║
║  │  55.1%   │ │  0.531   │ │ Recall   │         ║
║  │          │ │          │ │  41.9%   │         ║
║  └──────────┘ └──────────┘ └──────────┘         ║
║                                                  ║
║  Model type: Logistic Regression (Scikit-learn)  ║
║  Dataset: SisFall Enhanced (binary, test split)  ║
║  Window size: 512 samples · Features: 16         ║
║  Test windows: 56,651                            ║
║                                                  ║
║  ─────────────────────────────────────────────  ║
║  📋  System Information                          ║
║  Backend: FastAPI · Database: SQLite             ║
║  Frontend: Streamlit 1.67                        ║
║  Purpose: Undergraduate HCI project (2026)       ║
╚══════════════════════════════════════════════════╝
```

**Annotations:**
- **J1 — Disclaimer Banner:** Prominent warning that this is a research prototype.
- **J2 — Metric Cards:** Actual trained model metrics (not fabricated).
- **J3 — Technical Details:** Model type, dataset, window size for academic transparency.

---

## Wireframe Coverage vs STN States

| STN State | Wireframe Screen | Covered |
|---|---|---|
| NORMAL | Screen 1 | ✅ |
| COUNTDOWN | Screen 2 | ✅ |
| ALERTED | Screen 3 | ✅ |
| Cancel Confirmation | Screen 4 | ✅ |
| Caregiver NORMAL | Screen 5 | ✅ |
| Caregiver ALERTED | Screen 6 | ✅ |
| Caregiver ACKNOWLEDGED | Screen 7 | ✅ |
| Incident History | Screen 8 | ✅ |
| Device Simulator | Screen 9 | ✅ |
| About / Model Info | Screen 10 | ✅ |
