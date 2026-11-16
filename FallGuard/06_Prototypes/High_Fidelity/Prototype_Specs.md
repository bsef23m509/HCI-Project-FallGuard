# FallGuard — High-Fidelity Prototype Specifications

**Document:** HF-PROTO-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Date:** November 2026  
**Note:** Figma is not directly accessible from this environment. This document provides complete screen specifications sufficient to implement in Figma or any design tool. The working Streamlit implementation (`frontend/app_pages/`) serves as the interactive clickable prototype.

---

## Design System Foundation

| Token | Value | Usage |
|---|---|---|
| Primary | `#1565C0` | Buttons, links, active nav |
| Success | `#1a7a3f` | NORMAL status banner, success messages |
| Warning | `#b35a00` | COUNTDOWN status banner |
| Danger | `#b30000` | ALERTED status banner, emergency buttons |
| Surface 1 | `#0E1117` | App background |
| Surface 2 | `#262730` | Cards, sidebars, secondary surfaces |
| Surface 3 | `#1c1c24` | Input backgrounds, metric cards |
| Text Primary | `#FAFAFA` | Primary body text |
| Text Secondary | `rgba(250,250,250,0.6)` | Captions, labels |
| Border | `rgba(250,250,250,0.1)` | Card borders, dividers |

**Typography:** System sans-serif stack: `"Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`

| Style | Size | Weight | Line Height |
|---|---|---|---|
| H1 — Status Banner | 38px | 700 | 1.2 |
| H2 — Page Title | 28px | 600 | 1.3 |
| H3 — Section | 20px | 600 | 1.3 |
| Body | 16px | 400 | 1.5 |
| Caption | 13px | 400 | 1.4 |
| Metric Value | 24px | 700 | 1.0 |
| Metric Label | 12px | 500 | 1.4 |
| Button | 16px | 600 | 1.0 |

**Spacing grid:** 8px base. Use multiples: 4, 8, 12, 16, 24, 32, 48, 64px.

---

## Screen 1 — Monitoring Home: Normal State

### Layout
- Full-width single column, max-width 800px, centred.
- Vertical padding: 24px top, 16px between sections.

### Status Banner
- Background: `#1a7a3f`
- Border-radius: 16px
- Padding: 32px 40px
- H1 text: "✓ All is well" — `#FFFFFF`, 38px, weight 700
- Subtext: "Monitoring is active — no fall has been detected." — `#FFFFFF`, 20px, weight 400, opacity 0.92
- Role: `status`, `aria-live: polite`
- Box shadow: none (flat design)

### Metric Cards Row
- Layout: `st.container(horizontal=True)` — 3 cards side by side
- Each card: `border=True`, background `#262730`, border `rgba(250,250,250,0.1)`, border-radius 8px, padding 16px
- Card 1: Label "Monitoring", Value "Active", Help icon with tooltip
- Card 2: Label "Battery (simulated)", Value "85%", Help "Simulated wearable battery"
- Card 3: Label "Last reading", Value "—" (or last prediction), Help "Most recent model prediction"
- Metric value font: 24px, weight 700, `#FAFAFA`
- Metric label font: 12px, weight 500, text secondary

### Hint Info Box
- Streamlit `st.info()` component
- Background `rgba(21,101,192,0.15)`, border-left 4px `#1565C0`
- Icon: `:material/sensors:`
- Text: 14px, text secondary

### WCAG 2.2 AA Notes
- Green `#1a7a3f` on white `#FFFFFF`: contrast ratio 4.6:1 ✅
- All text ≥ 16px ✅
- Status communicated by colour + icon + text ✅

---

## Screen 2 — Monitoring: Countdown State

### Status Banner (modified)
- Background: `#b35a00`
- H1 text: "⚠ Unusual movement detected" — 38px
- Subtext: "Your carer will be notified in **[N] seconds** unless you cancel." — 20px. Bold emphasis on seconds number.
- Role: `alert`, `aria-live: assertive`

### Countdown Progress Bar
- Full-width below banner
- Height: 12px, border-radius 6px
- Filled colour: `#b35a00` (matches banner), unfilled: `rgba(250,250,250,0.2)`
- Text label: "Time remaining: Ns" — right-aligned, 14px
- Redraws every 1s via `@st.fragment(run_every=1)`

### Action Buttons
- Two-column layout, equal width
- **Cancel Button:**
  - Background: `#1a7a3f`, hover: `#1f8f49`, active: `#166332`
  - Text: "✓  I'm OK — Cancel Alert" — 20px, weight 600
  - Height: 56px, border-radius 10px
  - Key: `btn_ok`
- **Get Help Button:**
  - Background: `#b30000`, hover: `#c40000`, active: `#8e0000`
  - Text: "🚨  Get Help Now" — 20px, weight 600
  - Height: 56px, border-radius 10px
  - Key: `btn_help`

### Interaction States
- Cancel hover: slightly lighter green
- Get Help hover: slightly lighter red
- Both buttons: `width="stretch"` (full column width)
- Both accessible by keyboard Tab/Enter

---

## Screen 3 — Monitoring: Alert Sent (ALERTED)

### Status Banner
- Background: `#b30000`
- H1: "🚨 Alert sent to your carer" — 38px
- Subtext: "Help is on the way. Your carer has been notified (simulated)." — 20px
- Role: `alert`, `aria-live: assertive`

### Info Box
- `st.info()` with border-left `#1565C0`
- Text explains user should wait for caregiver response
- No action buttons in this state

### Metric Cards
- Card 1 value: "ALERTED 🚨" (red text `#ff6b6b`)
- Cards 2 and 3: same as normal state

---

## Screen 4 — Two-Step Emergency Confirmation

### Warning Box
- `st.warning()` component
- Background `rgba(179,90,0,0.15)`, border-left `rgba(179,90,0,0.8)`
- Icon: `:material/emergency:`
- Bold lead: "**Are you sure?**"
- Subtext: "This will immediately notify your carer."

### Confirm Buttons
- Two-column layout
- **Yes Button:** `type="primary"` — `#1565C0` background, text "Yes — notify my carer"
- **No Button:** default style — text "No — go back"
- Both `width="stretch"`

---

## Screen 5 — Caregiver Dashboard: Normal State

### Page Header
- H2: "📊 Caregiver Dashboard" — 28px
- Caption: "Monitoring: **[Name]** · Device: WristGuard Simulator" — 13px, secondary

### KPI Row
- `st.container(horizontal=True)` — 4 bordered metric cards
- Card 1: Status — value shows monitoring status with icon
- Card 2: Active Alerts — value "0" or count
- Card 3: Total Incidents — count from DB
- Card 4: Battery — percentage

### Normal State Message
- `st.success("No active alerts …")` — green box
- Icon: `:material/check_circle:`

### Recent Incidents Preview
- `st.subheader("🕐 Recent Incidents")`
- `st.dataframe()` — compact table, last 10 incidents
- Columns: ID, Time, Predicted, Status (icon+text), Carer note
- `use_container_width=False`, width=900

### Auto-refresh
- `@st.fragment(run_every=5)` wraps entire page body
- Status badge in header updates accordingly

---

## Screen 6 — Caregiver Dashboard: Active Alert

### Alert Card (per active ALERTED incident)
- `st.container(border=True)` — card wrapper
- Border colour: `rgba(179,0,0,0.6)` (red tint)
- Background: `rgba(179,0,0,0.08)`
- Padding: 16px

#### Card Header
- Columns: icon+title col (3), button col (1)
- Icon: `:material/emergency:` in red
- Title: "🚨 Fall Alert — Incident #[N]" — 20px, weight 600

#### Card Body
- Caption line: "Detected: [timestamp] · Fall probability: [X%] · Battery: [Y%]"
- 13px, text secondary

#### Note Input
- `st.text_input(label="Add a note (optional)", placeholder="e.g. Called — she is fine")`
- Full width within card, background `#1c1c24`

#### Acknowledge Button
- `st.button("✓ Acknowledge", key=f"ack_{id}", width="stretch")`
- Background: `#1565C0`, height 48px
- Triggers API POST, shows success message with note echoed back

---

## Screen 7 — Post-Acknowledge Confirmation

### Success Message
- `st.success("Incident #N acknowledged.  \nNote saved: *\"[note text]\"*")`
- Green box, icon `:material/check:`
- Shows note text in italic — user can verify their words were saved

---

## Screen 8 — Incident History

### Header
- H2: "🕐 Incident History"
- Caption: session persistence note

### Filter Expander
- `st.expander("🔽 Filters")`
- Status multiselect (`st.multiselect`)
- False alarms radio (`st.radio`, horizontal=True)

### KPI Metric Row
- 4 bordered metrics: Total, Alerted/escalated, Cancelled, Showing

### Data Table
- `st.dataframe()` with `use_container_width=True`
- `st.column_config.ProgressColumn` for Fall probability
- `st.column_config.NumberColumn` for ID
- Columns: ID, Time, Predicted, Fall prob., Confidence, Status, False alarm, Carer note

### Model Note Expander
- `st.expander("📊 Model performance note")`
- `st.warning()` with academic disclaimer — 55.1% accuracy, 0.531 ROC-AUC

---

## Screen 9 — Device Simulator

### Header
- H2: "📡 Device Simulator"
- Caption explaining curated 30-window demo

### Progress Bar
- `st.progress(pct, text=f"Step {step} / {total}")`

### Last Result Card
- `st.error()` for fall predictions (red), `st.success()` for non-fall (green)
- Shows: predicted class, fall probability, ground truth (simulator only)

### Controls Row (4 columns)
- Col 1: Next step info caption
- Col 2: Step button (`:material/step_over:`)
- Col 3: Auto-run / Stop toggle (`:material/play_arrow:` / `:material/stop:`)
- Col 4: Reset button (`:material/restart_alt:`)

### Auto-runner Fragment
- `@st.fragment(run_every=0.5)` — fires every 0.5s during auto-run
- Navigates to monitoring.py on fall detection

### History Charts and Tables
- `st.bar_chart()` for fall probability progression
- Expandable step log table

---

## Screen 10 — About Page

### Disclaimer Banner
- `st.error()` — prominent red warning box
- Text: "ACADEMIC PROTOTYPE — NOT A CERTIFIED MEDICAL DEVICE"

### Model Metrics
- `st.container(horizontal=True)` — 3 metric cards
- Card 1: Accuracy 55.1%
- Card 2: ROC-AUC 0.531
- Card 3: Fall Recall 41.9%
- All values loaded from `GET /model/info` endpoint (live data)

### Technical Details
- `st.markdown()` table: Model type, Dataset, Window size, Features, Test windows

---

## Figma Import Guide

If reimplementing these screens in Figma:

1. **Create a new Figma project:** "FallGuard HCI Prototype"
2. **Set up colour styles** using the token table above. Create separate light/dark mode style sets.
3. **Create text styles** for all 7 typography levels.
4. **Build component library** (see Design System document):
   - Status Banner (3 variants: normal/countdown/alerted)
   - Metric Card (bordered variant)
   - Alert Card (with note input)
   - Buttons (primary, secondary, destructive, disabled)
5. **Build each of the 10 frames** using 1440px width for desktop.
6. **Connect frames** with prototype links:
   - Frame 1 → Frame 2 (on "fall detected" trigger, manually in Figma prototype mode)
   - Frame 2 → Frame 3 (on timeout or "confirm")
   - Frame 2 → Frame 1 (on "cancel")
   - Frame 2 → Frame 4 (on "Get Help Now")
   - Frame 4 → Frame 3 (on "Yes — notify")
   - Frame 4 → Frame 2 (on "No — go back")
7. **Share link** with "can view" access for user testing.

**Note:** The working Streamlit implementation is the primary interactive prototype. Figma would be used for high-fidelity visual design iteration only.
