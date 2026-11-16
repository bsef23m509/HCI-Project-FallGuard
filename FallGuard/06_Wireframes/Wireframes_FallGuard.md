# FallGuard — Annotated Wireframes
**Status:** Low-fidelity text wireframes (ASCII). High-fidelity Figma prototype pending.  
**Version:** 1.0 | **Date:** 2026-11-16

---

## Screen inventory

| ID | Screen | Primary user | Priority |
|---|---|---|---|
| WF-01 | My Monitoring — Normal state | Margaret (elderly) | Must have |
| WF-02 | My Monitoring — Countdown state | Margaret | Must have |
| WF-03 | My Monitoring — Alerted state | Margaret | Must have |
| WF-04 | Caregiver Dashboard — Normal | David | Must have |
| WF-05 | Caregiver Dashboard — Active alert | David | Must have |
| WF-06 | Incident History | David | Should have |
| WF-07 | Device Simulator | Demo / researcher | Should have |
| WF-08 | About & Model | All | Could have |

---

## WF-01: My Monitoring — Normal State

```
┌─────────────────────────────────────────────────────────────────┐
│  ≡  FallGuard                              [My Monitoring]      │  ← Sidebar nav
├───────────────────────────────────────────────┬─────────────────┤
│                                               │  Navigation     │
│  🛡️  Your Safety Monitor                     │  ───────────    │
│  FallGuard is watching over you.             │  My Monitoring  │
│                                               │  ─── Caregiver  │
│  ┌────────────────────────────────────┐       │  Dashboard      │
│  │  ✓  All is well        [GREEN BG] │       │  Incident       │
│  │  Monitoring is active —            │       │  History        │
│  │  no fall has been detected.        │       │  ─── Tools ─── │
│  └────────────────────────────────────┘       │  Device Sim.    │
│                                               │  About & Model  │
│  ─────────────────────────────────────        │                 │
│  [Monitoring: Active] [Battery: 85%]          │                 │
│  [Last reading: —   ]                         │                 │
│                                               │                 │
│  ℹ  To generate an event, open               │                 │
│     Device Simulator in the sidebar.          │                 │
└───────────────────────────────────────────────┴─────────────────┘

ANNOTATIONS:
A1 — Status banner covers full width; min 2rem padding; colour = #1a7a3f (green).
A2 — Heading "✓ All is well" at 2.4rem (38px). Critical for low-vision users.
A3 — Sub-text at 1.3rem (20px). Plain language; no technical jargon.
A4 — Metric cards use st.metric(border=True). min-height 48px each.
A5 — Navigation in sidebar; always visible. Active page highlighted.
```

---

## WF-02: My Monitoring — Countdown State (ALERT ACTIVE)

```
┌─────────────────────────────────────────────────────────────────┐
│  ≡  FallGuard                              [My Monitoring]      │
├───────────────────────────────────────────────┬─────────────────┤
│                                               │  Navigation     │
│  🛡️  Your Safety Monitor                     │  (same as WF-01)│
│                                               │                 │
│  ┌────────────────────────────────────┐       │                 │
│  │  ⚠  Unusual movement detected     │       │                 │
│  │                       [AMBER BG]   │       │                 │
│  │  Your carer will be notified in    │       │                 │
│  │  ████████████████░░░  24 seconds   │       │                 │
│  │  unless you cancel.                │       │                 │
│  └────────────────────────────────────┘       │                 │
│  [Progress bar: 24/30 = 80% remaining]        │                 │
│                                               │                 │
│  ┌─────────────────────┐ ┌──────────────────┐ │                 │
│  │  ✓ I'm OK           │ │ 🚨 Get Help Now  │ │                 │
│  │  Cancel Alert       │ │                  │ │                 │
│  │  [GREEN BUTTON]     │ │  [RED BUTTON]    │ │                 │
│  └─────────────────────┘ └──────────────────┘ │                 │
│  Button height: 56px min. Font: 1.3rem.       │                 │
│                                               │                 │
│  ─────────────────────────────────────        │                 │
│  [Monitoring: Active] [Battery: 82%]          │                 │
│  [Last reading: Fall ] Fall prob: 0.731       │                 │
└───────────────────────────────────────────────┴─────────────────┘

ANNOTATIONS:
A1 — Amber banner (#b35a00) with white text; WCAG contrast ratio ≥ 4.5:1.
A2 — Progress bar countdown auto-updates every 1 second (server-computed).
A3 — "I'm OK" button: left half of screen, green, calls POST /incidents/{id}/cancel.
A4 — "Get Help Now" button: right half, red, calls POST /incidents/{id}/confirm.
A5 — Both buttons ≥ 56px height for accessibility (WCAG 2.5.5 Target Size).
A6 — Only these two buttons visible; no other actions to reduce cognitive load.
A7 — Section reruns every 1 second via @st.fragment(run_every=1).
```

---

## WF-03: My Monitoring — Alerted State

```
┌─────────────────────────────────────────────────────────────────┐
│  ≡  FallGuard                              [My Monitoring]      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  🛡️  Your Safety Monitor                                        │
│                                                                 │
│  ┌──────────────────────────────────────────────────────┐       │
│  │  🚨  Alert sent to your carer          [RED BG]      │       │
│  │  Help is on the way.                                 │       │
│  │  Your carer has been notified (simulated).           │       │
│  └──────────────────────────────────────────────────────┘       │
│                                                                 │
│  ┌──────────────────────────────────────────────────────┐       │
│  │  ℹ  Waiting for caregiver                           │       │
│  │  Your carer has been notified. If this was a        │       │
│  │  false alarm, ask your carer to cancel it on the   │       │
│  │  Caregiver Dashboard.                               │       │
│  └──────────────────────────────────────────────────────┘       │
│                                                                 │
│  [Monitoring: Active] [Battery: 82%] [Last reading: Fall]       │
└─────────────────────────────────────────────────────────────────┘

ANNOTATIONS:
A1 — No action buttons: user cannot dismiss the ALERTED state themselves.
      Only caregiver can acknowledge. Prevents accidental dismissal.
A2 — Large red banner (#b30000) for maximum visibility.
A3 — Info box explains what will happen next in simple language.
```

---

## WF-04: Caregiver Dashboard — Normal State

```
┌─────────────────────────────────────────────────────────────────┐
│  ≡  FallGuard                        [Caregiver Dashboard]      │
├─────────────────────────────────────────────────────────────────┤
│  📊 Caregiver Dashboard                                         │
│  Monitoring: Margaret Chen · Device: WristGuard Simulator       │
│                                                                 │
│  ✅ Margaret Chen — monitoring is active and all readings normal │
│                                                                 │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌───────┐ │
│  │ Active   │ │ Total    │ │ Acknowledged│ │ False   │ │Battery│ │
│  │ alerts   │ │ incidents│ │          │ │ alarms  │ │       │ │
│  │    0     │ │    4     │ │    2     │ │    1    │ │  85%  │ │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └───────┘ │
│                                                                 │
│  🔔 Active alerts                                               │
│  ✅ No active alerts — monitoring is normal.                    │
│                                                                 │
│  ───────────────────────────────────────────────────────────── │
│  📅 Recent incidents                                            │
│  ┌────┬──────────────────┬──────────┬──────┬────────────────┐  │
│  │ ID │ Time             │ Predicted│ Conf │ Status         │  │
│  │ 4  │ 2026-11-16 14:32 │ Fall     │ 0.73 │ ⚪ CANCELLED   │  │
│  │ 3  │ 2026-11-16 12:11 │ Fall     │ 0.68 │ 🟢 ACKNOWLEDGED│  │
│  │ 2  │ 2026-11-16 10:44 │ Fall     │ 0.81 │ 🟢 ACKNOWLEDGED│  │
│  │ 1  │ 2026-11-16 09:03 │ Fall     │ 0.61 │ ⚪ CANCELLED   │  │
│  └────┴──────────────────┴──────────┴──────┴────────────────┘  │
└─────────────────────────────────────────────────────────────────┘

ANNOTATIONS:
A1 — KPI row uses st.container(horizontal=True) with st.metric(border=True).
A2 — Section auto-refreshes every 5 seconds via @st.fragment(run_every=5).
A3 — Status banner colour reflects current monitoring state.
A4 — Recent incidents preview limited to 10 rows; full list on History page.
```

---

## WF-05: Caregiver Dashboard — Active Alert

```
┌─────────────────────────────────────────────────────────────────┐
│  ≡  FallGuard                        [Caregiver Dashboard]      │
├─────────────────────────────────────────────────────────────────┤
│  📊 Caregiver Dashboard                                         │
│                                                                 │
│  🚨 Margaret Chen — an emergency alert has been sent.           │
│     Acknowledge below once you have responded.                  │
│                                                                 │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌───────┐ │
│  │ Active   │ │ Total    │ │Acknowledged│ │ False   │ │Battery│ │
│  │    1     │ │    5     │ │    2     │ │    1    │ │  82%  │ │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └───────┘ │
│                                                                 │
│  🔔 Active alerts                                               │
│  ┌──────────────────────────────────────────┬──────────────────┐│
│  │ Incident #5  🔴 ALERTED  |  Fall (0.73)  │ [text input     ]││
│  │ Detected: 14:32:01                       │ "Add a note…"   ]││
│  │ Fall probability: 0.731  Battery: 82%    │                  ││
│  │ Ground truth: fall                       │ [✓ Acknowledge] ││
│  └──────────────────────────────────────────┴──────────────────┘│
└─────────────────────────────────────────────────────────────────┘

ANNOTATIONS:
A1 — Incident card uses st.container(border=True) for visual grouping.
A2 — Acknowledge button calls POST /incidents/{id}/acknowledge with note.
A3 — Caregiver note is optional; max 500 characters.
A4 — Ground truth label shown for model evaluation transparency.
A5 — Card disappears after acknowledgement (incident leaves ALERTED state).
```

---

## WF-06: Incident History

```
┌─────────────────────────────────────────────────────────────────┐
│  ≡  FallGuard                           [Incident History]      │
├─────────────────────────────────────────────────────────────────┤
│  📅 Incident History                                            │
│  All incidents generated during this session.                   │
│                                                                 │
│  ▼ Filters                                                      │
│  Status: [DETECTED][ALERTED][✓CANCELLED][✓ACKNOWLEDGED]...     │
│  False alarms: (●) All  ( ) False alarms only  ( ) True events  │
│                                                                 │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐          │
│  │  Total   │ │Alerted/  │ │Cancelled │ │ Showing  │          │
│  │    5     │ │escalated │ │  (false) │ │    5     │          │
│  │          │ │    3     │ │    2     │ │          │          │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘          │
│                                                                 │
│  ┌────┬──────────┬──────────┬───────────┬──────────┬──────────┐│
│  │ ID │ Time     │ G.Truth  │ Predicted │ FallProb │ Status   ││
│  │  5 │14:32:01  │ Fall     │ Fall      │ ████ 0.73│🔴 ALERTED││
│  │  4 │14:30:55  │ Non-fall │ Non-fall  │ ░░░  0.21│⚪ CANCEL ││
│  │  3 │12:11:03  │ Fall     │ Fall      │ ████ 0.68│🟢 ACK    ││
│  └────┴──────────┴──────────┴───────────┴──────────┴──────────┘│
│                                                                 │
│  ⚠ Model performance note (expand)                             │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │ The model achieves 55.1% accuracy / 0.531 AUC — near      │ │
│  │ chance. Compare Ground truth vs Predicted to see errors.  │ │
│  └────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

---

## WF-07: Device Simulator

```
┌─────────────────────────────────────────────────────────────────┐
│  ≡  FallGuard                          [Device Simulator]       │
├─────────────────────────────────────────────────────────────────┤
│  📡 Device Simulator                                            │
│  Replays SisFall test-set windows through the LR model.         │
│                                                                 │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │  Simulation controls                                       │ │
│  │  Start at window index: [______2341______]  (0 – 56651)   │ │
│  │  [▶ Step (single window)]  [⏵ Auto-run]                   │ │
│  │  [🗑 Clear history]                                        │ │
│  └────────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ℹ Auto-running… Current window: 2345 / 56651                  │
│                                                                 │
│  📈 Prediction timeline  (2345 windows processed)              │
│  ▁▁▁▂▁▃▅▄▂▁▁▂▄█▄▂▁▁▃▅▅▄▃▂▁▁▄▆▇▅▃▂▁▁▂▃▄▅▄▃▂▁ (fall probability) │
│                                                                 │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐          │
│  │ Windows  │ │ Falls    │ │Incidents │ │ GT Falls │          │
│  │processed │ │predicted │ │ created  │ │          │          │
│  │   2345   │ │   312    │ │   298    │ │   781    │          │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘          │
│                                                                 │
│  ▶ Last 10 windows (expand)                                     │
│  ▶ Dataset information (expand)                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Design System Notes

### Typography hierarchy (Elderly interface)
| Element | Size | Weight | Colour |
|---|---|---|---|
| Status banner heading | 2.4rem (38px) | 700 | White on colour background |
| Status sub-text | 1.3rem (21px) | 400 | White on colour background |
| Action button text | 1.3rem | 600 | White on colour background |
| Body text | 1rem (16px) | 400 | #1A1A2E on white |
| Captions | 0.85rem (14px) | 400 | Muted |

### Colour palette
| Semantic | Hex | Use |
|---|---|---|
| Normal / success | #1a7a3f | NORMAL state banner, "I'm OK" button |
| Warning / countdown | #b35a00 | COUNTDOWN state banner |
| Alert / danger | #b30000 | ALERTED state banner, "Get Help" button |
| Primary (brand) | #1565C0 | Navigation active, primary actions |
| Background | #FFFFFF | Page background |
| Secondary bg | #F3F6FA | Cards, containers |
| Text | #1A1A2E | All body text |

### Accessibility compliance
- WCAG 2.2 AA contrast ratio ≥ 4.5:1 for all text/background combinations
- Touch targets ≥ 48 × 48 dp (WCAG 2.5.5)
- Status communicated by colour + icon + text (WCAG 1.4.1 — not colour alone)
- Font size ≥ 16px for body text (WCAG 1.4.4)
- Alert states use `role="alert"` and `aria-live="assertive"` for screen readers
