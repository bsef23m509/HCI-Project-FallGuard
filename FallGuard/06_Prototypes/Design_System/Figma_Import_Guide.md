# FallGuard — Figma Import Guide

## What you have
- `figma_tokens.json` — Design tokens in W3C / Tokens Studio format (colours, typography, spacing, component specs)
- `Prototype_Specs.md` — Screen-by-screen layout and interaction specifications
- `Design_System.md` — Full design system documentation

---

## Method 1 — Import Design Tokens (Tokens Studio Plugin)

This imports all colours, typography, spacing, and component specs directly into Figma as styles you can apply to any element.

**Step 1 — Install the plugin**
1. Open Figma → Community (left sidebar)
2. Search **"Tokens Studio for Figma"**
3. Click **Install**

**Step 2 — Open the plugin on your file**
1. Create a new Figma file (or open an existing one)
2. Right-click anywhere on the canvas → **Plugins → Tokens Studio for Figma**

**Step 3 — Import the JSON**
1. In the Tokens Studio panel, click **Settings** (gear icon)
2. Under **Token Storage**, select **Local File / JSON**
3. Click **Load from File** (or paste the JSON directly)
4. Navigate to: `FallGuard/06_Prototypes/Design_System/figma_tokens.json`
5. Click **Apply All Tokens**

**What gets imported:**
- ✅ Colour styles: primary, success, warning, danger, surface, text, border
- ✅ Text styles: 8 font sizes from xs (12px) to 3xl (40px)
- ✅ Spacing: 4px grid (4/8/12/16/24/32/48/64px)
- ✅ Border radius: sm/md/lg/xl/full
- ✅ Component specs: buttons, status banners, metric cards, incident cards

---

## Method 2 — Manual Style Setup (No Plugin)

If you prefer not to use a plugin:

### Colour Styles to create (Figma → Design → Local Styles → +)

| Style Name | Hex Value | Usage |
|---|---|---|
| `Brand/Primary` | `#1565C0` | Buttons, links, focus rings |
| `Brand/Primary Light` | `#1976D2` | Hover states |
| `Status/Normal` | `#1a7a3f` | Monitoring OK — green banner |
| `Status/Countdown` | `#b35a00` | Warning — amber banner |
| `Status/Alerted` | `#b30000` | Emergency — red banner |
| `Surface/Background` | `#0E1117` | Page background |
| `Surface/Secondary` | `#262730` | Cards |
| `Surface/Elevated` | `#2D3043` | Modals |
| `Text/Primary` | `#FAFAFA` | Body text |
| `Text/Secondary` | `#B0B8C1` | Captions |
| `Text/Disabled` | `#6B7280` | Disabled elements |
| `Border/Default` | `#3D4451` | Card outlines |

### Text Styles to create

| Style Name | Size | Weight | Line Height |
|---|---|---|---|
| `Heading/StatusBanner` | 40px | Bold (700) | 1.2 |
| `Heading/H1` | 32px | Bold (700) | 1.2 |
| `Heading/H2` | 24px | Semibold (600) | 1.3 |
| `Body/Large` | 18px | Regular (400) | 1.5 |
| `Body/Base` | 16px | Regular (400) | 1.5 |
| `Body/Small` | 14px | Regular (400) | 1.5 |
| `Caption` | 12px | Regular (400) | 1.5 |

---

## Method 3 — Start from the Figma Community

FallGuard uses a **healthcare dashboard** design pattern. These free community files are compatible:

1. Search Figma Community for **"Healthcare Dashboard Dark"**
2. Duplicate a suitable template
3. Replace the colour styles with FallGuard's palette (see table above)
4. Build screens based on `Prototype_Specs.md` specifications

---

## Key Screens to Build in Figma

Build these 10 screens — each has a detailed spec in `Prototype_Specs.md`:

| Screen | Key Design Features |
|---|---|
| 1. Monitoring — Normal | Large green banner, 3 metric cards, grey hint box |
| 2. Monitoring — Countdown | Amber banner, progress bar, two large buttons |
| 3. Monitoring — Alert Sent | Red banner, info box, instruction text |
| 4. Monitoring — Confirm Dialog | Warning dialog, Yes/No buttons with confirmation prompt |
| 5. Caregiver Dashboard — Normal | KPI row, recent incidents preview |
| 6. Caregiver Dashboard — Active Alert | Red-bordered incident card, Acknowledge button |
| 7. Caregiver Dashboard — Acknowledge Modal | Text input for note, Confirm Acknowledge button |
| 8. Incident History | Filter bar, data table with progress bar column |
| 9. Device Simulator | Progress bar, result card, Step/Auto-run/Stop/Reset buttons |
| 10. About / Model Info | Metric tiles, accuracy disclaimer warning box |

---

## Component Library Reference

Build these reusable components:

### Status Banner
- Size: Full width, padding 32px × 40px, border-radius 16px
- Variants: Normal (green), Countdown (amber), Alerted (red)
- Contains: H1 heading (40px bold white) + body paragraph (18px white 92% opacity)

### Large Button
- Size: Full width, min-height 56px, border-radius 10px
- Variants: Cancel (green #1a7a3f), Help (red #b30000), Primary (blue #1565C0)
- Label: 18-20px semibold white

### Metric Card
- Size: Flexible width, padding 16px, border 1px #3D4451, border-radius 12px
- Contains: label (14px secondary text) + value (28px bold white)

### Incident Card
- Border: 2px red when active alert, 1px grey when normal
- Contains: header row (time, fall probability) + action row (Acknowledge button)

---

## Linking to the Working Prototype

Since the working Streamlit app IS the high-fidelity prototype, you can:

1. **Screenshot each state** of the running app
2. Import screenshots into Figma with **Place Image**
3. Add **interaction hotspots** using Figma's prototype mode (R → draw hotspot → link to frame)
4. Present as a clickable prototype from the Figma prototype URL

This gives you a Figma prototype backed by the actual live application.

---

## File Locations

| File | Path |
|---|---|
| Design tokens JSON | `06_Prototypes/Design_System/figma_tokens.json` |
| Design system doc | `06_Prototypes/Design_System/Design_System.md` |
| Prototype specs | `06_Prototypes/High_Fidelity/Prototype_Specs.md` |
| Low-fi wireframes | `06_Prototypes/Low_Fidelity/Wireframes_LowFi.md` |
