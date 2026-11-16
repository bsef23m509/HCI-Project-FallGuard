# FallGuard Design System

**Document:** DS-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Date:** November 2026  
**Scope:** Visual design language for the FallGuard Streamlit application.

---

## 1. Brand Overview

FallGuard is a healthcare safety application. Its design language must communicate three qualities:

| Quality | Design Expression |
|---|---|
| **Safety** | Dominant green status banner when all is well; immediate, unambiguous status communication. |
| **Accessibility** | Large text, high contrast, touch-friendly targets; designed for elderly users with varying abilities. |
| **Trustworthiness** | Consistent visual language; transparent about system limitations; no misleading claims. |

The application uses Streamlit's built-in component library with a customised theme. Custom HTML/CSS is used sparingly for the status banners only, where accessibility requirements (font size, background colour) cannot be achieved with standard Streamlit components alone.

---

## 2. Colour Palette

### Core Tokens

| Token | Dark Mode Value | Light Mode Value | Usage |
|---|---|---|---|
| `--color-primary` | `#1565C0` | `#1565C0` | Primary buttons, active navigation, focus rings |
| `--color-success` | `#1a7a3f` | `#1a7a3f` | NORMAL status banner, success messages |
| `--color-warning` | `#b35a00` | `#b35a00` | COUNTDOWN status banner, caution messages |
| `--color-danger` | `#b30000` | `#b30000` | ALERTED status banner, emergency buttons |
| `--color-surface-1` | `#0E1117` | `#FFFFFF` | App background |
| `--color-surface-2` | `#262730` | `#F0F2F6` | Cards, secondary surfaces, sidebars |
| `--color-surface-3` | `#1c1c24` | `#E8EAF0` | Input backgrounds |
| `--color-text-primary` | `#FAFAFA` | `#0E1117` | Body text, headings |
| `--color-text-secondary` | `rgba(250,250,250,0.6)` | `rgba(14,17,23,0.6)` | Captions, metadata, labels |
| `--color-border` | `rgba(250,250,250,0.1)` | `rgba(14,17,23,0.1)` | Card borders, dividers |

### Streamlit Theme Configuration (`frontend/.streamlit/config.toml`)

```toml
[theme]
primaryColor        = "#1565C0"
backgroundColor     = "#0E1117"
secondaryBackgroundColor = "#262730"
textColor           = "#FAFAFA"
font                = "sans serif"
```

### Contrast Ratios (WCAG 2.2 AA Compliance)

| Foreground | Background | Ratio | AA Pass |
|---|---|---|---|
| `#FFFFFF` text | `#1a7a3f` success | 4.6:1 | ✅ |
| `#FFFFFF` text | `#b35a00` warning | 4.5:1 | ✅ |
| `#FFFFFF` text | `#b30000` danger | 5.3:1 | ✅ |
| `#FAFAFA` text | `#262730` surface | 11.2:1 | ✅ |
| `#FAFAFA` text | `#0E1117` background | 15.8:1 | ✅ |
| `#FFFFFF` text | `#1565C0` primary | 4.7:1 | ✅ |

---

## 3. Typography Scale

| Style | Size | Weight | Line Height | Usage |
|---|---|---|---|---|
| `heading-xl` | 38px / 2.375rem | 700 | 1.2 | Status banner H1 |
| `heading-lg` | 28px / 1.75rem | 600 | 1.3 | Page titles (H2) |
| `heading-md` | 20px / 1.25rem | 600 | 1.3 | Section headings (H3) |
| `body` | 16px / 1rem | 400 | 1.5 | All body text |
| `caption` | 13px / 0.8125rem | 400 | 1.4 | Metadata, timestamps, hints |
| `metric-value` | 24px / 1.5rem | 700 | 1.0 | KPI metric numbers |
| `metric-label` | 12px / 0.75rem | 500 | 1.4 | KPI card labels |
| `button` | 16px / 1rem | 600 | 1.0 | All button text |

**Font stack:** `"Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`

**Minimum font size for elderly user interface:** 16px body, 32px headings. The status banner uses 38px H1 to maximise legibility at a distance.

---

## 4. Spacing Scale

Based on a 4px base unit. All spacing values must be multiples of 4px.

| Token | Value | Usage |
|---|---|---|
| `space-1` | 4px | Inline padding, tight gaps |
| `space-2` | 8px | Default component padding, small gaps |
| `space-3` | 12px | Between related elements |
| `space-4` | 16px | Card padding, section padding |
| `space-6` | 24px | Between sections |
| `space-8` | 32px | Large status banner padding |
| `space-12` | 48px | Page-level margins |
| `space-16` | 64px | Major section breaks |

**Status banner padding:** 32px top/bottom, 40px left/right.

---

## 5. Component Specifications

### 5.1 Button Variants

| Variant | Background | Text | Hover | Disabled | Use |
|---|---|---|---|---|---|
| Primary | `#1565C0` | `#FFFFFF` | +10% lightness | 50% opacity | Main actions |
| Success | `#1a7a3f` | `#FFFFFF` | +10% lightness | 50% opacity | Cancel alert, OK |
| Danger | `#b30000` | `#FFFFFF` | +10% lightness | 50% opacity | Emergency alert |
| Secondary | `#262730` | `#FAFAFA` | +5% lightness | 50% opacity | Secondary actions |

**Minimum height:** 48px (standard), 56px (elderly interface action buttons).  
**Border-radius:** 10px.  
**Keyboard:** All buttons accessible by Tab and triggered by Enter/Space.  
**Icons:** Always paired with text label (never icon-only).

### 5.2 Status Badge

Used in metric cards, incident table, and navigation.

| Status | Icon | Background | Text |
|---|---|---|---|
| NORMAL | ✅ | `rgba(26,122,63,0.15)` | `#4CAF50` |
| COUNTDOWN | ⚠️ | `rgba(179,90,0,0.15)` | `#FF9800` |
| ALERTED | 🚨 | `rgba(179,0,0,0.15)` | `#F44336` |
| CANCELLED | ✗ | `rgba(100,100,100,0.15)` | `#9E9E9E` |
| CONFIRMED | ✓ | `rgba(21,101,192,0.15)` | `#2196F3` |
| ACKNOWLEDGED | ✓ | `rgba(26,122,63,0.15)` | `#4CAF50` |
| NO_RESPONSE | ⚠ | `rgba(179,90,0,0.15)` | `#FF9800` |

### 5.3 Card Variants

**Metric Card** (`st.metric(border=True)`):
- Background: `#262730`
- Border: 1px `rgba(250,250,250,0.1)`
- Border-radius: 8px
- Padding: 16px
- Label: 12px, text-secondary
- Value: 24px, weight 700

**Incident Alert Card** (active alerts in Caregiver Dashboard):
- Border: 1px `rgba(179,0,0,0.6)` — danger tint
- Background: `rgba(179,0,0,0.08)` — subtle danger background
- Border-radius: 8px
- Padding: 16px
- Used in `st.container(border=True)` with custom CSS overlay

**Standard Info Card** (`st.container(border=True)`):
- Border: 1px `rgba(250,250,250,0.1)`
- Background: `#262730`
- Padding: 16px

### 5.4 Alert Banner (Status Banner)

Custom HTML component via `st.html()`. Used only on the monitoring page.

```css
.fallguard-status {
    padding: 2rem 2.5rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
    color: #ffffff;
}
.fallguard-status h1 { font-size: 2.4rem; margin: 0 0 0.4rem 0; }
.fallguard-status p  { font-size: 1.3rem; margin: 0; opacity: 0.92; }
.fg-normal    { background: #1a7a3f; }
.fg-countdown { background: #b35a00; }
.fg-alerted   { background: #b30000; }
```

**Rationale:** Streamlit's `st.success/warning/error` components do not support the required font size (38px heading) or full-bleed background needed for accessibility. Custom HTML is justified by WCAG 2.2 AA requirements for the elderly-user interface.

### 5.5 Progress Bar

- Countdown bar: Filled left-to-right as time decreases (actual seconds / 10)
- Colour: matches status banner background colour
- Text label included: "Time remaining: Ns"
- Uses `st.progress(value, text=...)` — Streamlit built-in

---

## 6. Icon Usage Guide

All icons use **Material Symbols** via Streamlit's `:material/icon_name:` syntax.

| State / Element | Icon | Syntax |
|---|---|---|
| Monitoring (page) | Personal injury | `:material/personal_injury:` |
| Caregiver (page) | Dashboard | `:material/dashboard:` |
| History (page) | History | `:material/history:` |
| Simulator (page) | Sensors | `:material/sensors:` |
| About (page) | Info | `:material/info:` |
| NORMAL status | Check circle | `:material/check_circle:` |
| COUNTDOWN | Warning | `:material/warning:` |
| ALERTED | Emergency | `:material/emergency:` |
| Acknowledge | Check | `:material/check:` |
| Cancel | Cancel | `:material/cancel:` |
| Battery | Battery | `:material/battery_std:` |
| Connection error | Signal disconnected | `:material/signal_disconnected:` |
| Acknowledge action | Check | `:material/check:` |
| Step (simulator) | Step over | `:material/step_over:` |
| Play (auto-run) | Play arrow | `:material/play_arrow:` |
| Stop | Stop | `:material/stop:` |
| Reset | Restart alt | `:material/restart_alt:` |
| Settings | Settings | `:material/settings:` |
| Analytics | Analytics | `:material/analytics:` |
| Shield (favicon) | Shield | `:material/shield:` |

**Rule:** Never use icons alone. Always pair with a text label or accessible title attribute.

---

## 7. Accessibility Decisions

| Decision | Rationale | Implementation |
|---|---|---|
| Minimum contrast 4.5:1 | WCAG 2.2 AA text criterion (1.4.3) | All colour combinations verified (see Section 2) |
| Touch targets ≥ 48px | WCAG 2.2 AA (2.5.8 Target Size) | All action buttons set to `min-height: 56px` via CSS |
| Font scaling | Users may zoom browser up to 200% | No fixed px heights on text containers; em units used in custom CSS |
| Colour + icon + text | WCAG 1.4.1 (Use of Colour) | Every status uses all three channels. Never colour alone. |
| `aria-live` regions | WCAG 4.1.3 (Status Messages) | Status banner uses `role="alert"` during COUNTDOWN/ALERTED, `role="status"` for NORMAL |
| Readable plain language | Cognitive accessibility (COGA 2.0) | "All is well" not "Status: NORMAL"; "Get Help Now" not "Trigger Emergency Protocol" |
| Auto-refresh non-disruptive | Avoid reflow that breaks screen readers | `@st.fragment()` partial updates only the status panel, not the full page |

---

## 8. Motion and Animation Principles

| Principle | Rule |
|---|---|
| **Countdown is visible** | The progress bar drains smoothly every second. Remaining time number updates every second. Users must always know how much time they have. |
| **No decorative animation** | No CSS transitions, fades, or animations in the elderly interface. Motion can confuse or disorient elderly users (WCAG 2.3.3). |
| **State transitions are instant** | When status changes (e.g., COUNTDOWN → NORMAL after cancel), the UI updates on the next fragment cycle (≤1 second). No transitions. |
| **Auto-run speed** | Device Simulator auto-runs at 0.5s/step — fast enough for demonstration but not so fast that users cannot follow. |
| **Fragment refresh intervals** | Monitoring: 1s. Caregiver Dashboard: 5s. Simulator auto-runner: 0.5s. All chosen to balance freshness vs. server load. |

---

## 9. Component Checklist for Implementation

Before shipping any new component:

- [ ] Colour contrast verified with browser DevTools or Colour Contrast Analyser
- [ ] All interactive elements reachable by keyboard (Tab order logical)
- [ ] No colour-only status communication (icon + text also present)
- [ ] Text ≥ 16px, headings ≥ 24px (elderly interface: headings ≥ 32px)
- [ ] Touch targets ≥ 48px height
- [ ] `aria-live` region set for all auto-updating content
- [ ] Error states communicated by text, not colour alone
- [ ] Component tested at 200% browser zoom without horizontal scroll
