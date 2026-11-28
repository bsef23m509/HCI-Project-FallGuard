# FallGuard — User Stories

**Document:** US-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Date:** November 2026  
**Method:** Derived from personas (Margaret, David), empathy maps, as-is journey maps, and HTA analysis.

---

## Overview

This document records all user stories for the FallGuard system, covering both primary personas and system-level requirements. Stories are linked to requirements, use cases, and test cases for full traceability.

**Personas:**
- **Margaret** — 74-year-old elderly user living independently; low technology familiarity; primary concern is dignity and not worrying family unnecessarily.
- **David** — 48-year-old family caregiver (Margaret's son); moderate technology familiarity; needs fast alerts without being overwhelmed.

---

## User Stories — Margaret (Elderly User)

| Story ID | Persona | Story | Priority | Pain Point | HTA Task | Acceptance Criteria | Use Case | Test Case |
|---|---|---|---|---|---|---|---|---|
| US-01 | Margaret | As an elderly user, I want to see my current monitoring status at a glance, so that I know the system is working and I am protected. | Must Have | PP-01 (uncertainty about device) | HTA-M-1.1 | Status banner visible within 1 second of opening app. Displays NORMAL, COUNTDOWN, or ALERTED clearly. Text size ≥ 24px. | UC-01 | TC-01 |
| US-02 | Margaret | As an elderly user, I want to understand what an alert means in plain language, so that I do not panic or misunderstand the situation. | Must Have | PP-05 (alert severity unclear) | HTA-M-2.1 | Alert text uses plain English (e.g., "Unusual movement detected"). No medical jargon. Status icon accompanies every message. | UC-05 | TC-02 |
| US-03 | Margaret | As an elderly user, I want to cancel a false alarm within a short time window, so that my carer is not contacted unnecessarily. | Must Have | PP-02, PP-03 | HTA-M-2.2 | Cancel button ("I'm OK") visible during COUNTDOWN state. Cancellation completes within 2 clicks. Countdown timer shows remaining time. Alert does not escalate if cancelled within 10 seconds. | UC-07 | TC-05 |
| US-04 | Margaret | As an elderly user, I want to confirm a real emergency quickly, so that my carer is notified immediately when I need help. | Must Have | PP-03 | HTA-M-2.3 | "Get Help Now" button visible during COUNTDOWN state. Requires two-step confirmation to prevent accidental activation. Confirmation triggers ALERTED status. | UC-08 | TC-06 |
| US-05 | Margaret | As an elderly user, I want all text and buttons to be large enough to read without straining, so that I can use the app even with reduced vision. | Must Have | PP-07 | HTA-M-1.1 | Heading text ≥ 32px. Body text ≥ 16px. Buttons ≥ 48px height. Colour contrast ratio ≥ 4.5:1 (WCAG 2.2 AA). | UC-01 | TC-20 |
| US-06 | Margaret | As an elderly user, I want simple, consistent language throughout the app, so that I do not need to learn new terms or remember icons. | Should Have | PP-07 | HTA-M-1.0 | No abbreviations in primary interface. Status labels use same words in every screen. Icons always accompanied by text. | UC-01, UC-05 | TC-21 |
| US-07 | Margaret | As an elderly user, I want a single large help button that is always visible, so that I can call for help even if I am confused or frightened. | Must Have | PP-02 | HTA-M-2.3 | "Get Help Now" button always visible during COUNTDOWN state. Button colour is red (#b30000). Button is not hidden in a menu. | UC-08 | TC-07 |
| US-08 | Margaret | As an elderly user, I want to know the device battery level and whether monitoring is active, so that I am not left unmonitored without knowing it. | Should Have | PP-01 | HTA-M-1.2 | Battery percentage displayed on monitoring page. "Monitoring: Active" indicator visible. Data refreshes automatically every second. | UC-01 | TC-03 |

---

## User Stories — David (Family Caregiver)

| Story ID | Persona | Story | Priority | Pain Point | HTA Task | Acceptance Criteria | Use Case | Test Case |
|---|---|---|---|---|---|---|---|---|
| US-09 | David | As a caregiver, I want to see when a fall alert has been raised, so that I can respond quickly without searching through the app. | Must Have | PP-05 | HTA-D-2.1 | Alert card visible at top of Caregiver Dashboard during ALERTED state. Alert shown in red with warning icon. Alert card updates within 5 seconds of incident creation. | UC-09, UC-10 | TC-10 |
| US-10 | David | As a caregiver, I want to see details of the alert (time, fall probability, device battery), so that I can assess severity before responding. | Must Have | PP-08 | HTA-D-2.2 | Alert card shows: timestamp, fall probability score, incident ID, device battery. All values human-readable (e.g., "Fall probability: 87.3%"). | UC-10 | TC-11 |
| US-11 | David | As a caregiver, I want to acknowledge an alert, so that the system knows I have seen it and am responding. | Must Have | PP-05 | HTA-D-2.3 | Acknowledge button visible on alert card. Clicking acknowledge updates incident status to ACKNOWLEDGED. Dashboard refreshes to reflect new status. | UC-10 | TC-12 |
| US-12 | David | As a caregiver, I want to add a short note when acknowledging an alert, so that I can record what action I took. | Should Have | PP-08 | HTA-D-2.3 | Text input visible on alert card. Note is saved and displayed in incident history. Note visible in Incident History table under "Carer note" column. | UC-10 | TC-13 |
| US-13 | David | As a caregiver, I want to review a history of past incidents, so that I can identify patterns and discuss them with a GP or carer. | Should Have | PP-06 | HTA-D-3.1 | Incident History page lists all incidents. Table shows: ID, time, predicted class, fall probability, status, carer note. Incidents persist across browser sessions. | UC-12 | TC-15 |
| US-14 | David | As a caregiver, I want to filter the incident history by status or date, so that I can find the information I need quickly. | Could Have | PP-06 | HTA-D-3.1 | Filter by status (DETECTED, ALERTED, CANCELLED, ACKNOWLEDGED) works correctly. Filtered results update table immediately. | UC-12 | TC-16 |
| US-15 | David | As a caregiver, I want to see the monitored person's device battery, so that I know the device is charged and monitoring is reliable. | Should Have | PP-01 | HTA-D-1.2 | Battery percentage shown on Caregiver Dashboard. Value is sourced from last simulated incident. Marked clearly as "(simulated)". | UC-01 | TC-04 |
| US-16 | David | As a caregiver, I want to see a live overview of the monitored person's current status, so that I can check in without calling them. | Must Have | PP-05 | HTA-D-1.1 | Caregiver Dashboard shows current monitoring status (NORMAL/COUNTDOWN/ALERTED). Status displayed with KPI cards. Dashboard auto-refreshes every 5 seconds. | UC-01 | TC-09 |

---

## Mobile notification concept

| Story ID | Persona | Story | Priority | Requirement and use case | Acceptance |
|---|---|---|---|---|---|
| US-21 | David | As a caregiver away from the dashboard, I want my phone to notify me when an alert escalates so that I can open the right incident and respond. | Must for the mobile design | FR-20, UC-15 | A notification can arrive with the caregiver view closed. Tapping opens the related active alert. A cancellation before escalation suppresses it. Live delivery is pending. |

## System Stories

| Story ID | Persona | Story | Priority | Rationale | Acceptance Criteria | Use Case | Test Case |
|---|---|---|---|---|---|---|---|
| US-17 | System | As the system, I want to automatically escalate a DETECTED incident to ALERTED after 10 seconds with no user action, so that help is summoned even if the user is incapacitated. | Must Have | Covers unconscious/incapacitated fall scenario | If incident status is DETECTED and 10 seconds elapse with no cancel or confirm action, status must change to ALERTED. Backend computes this server-side from timestamp. | UC-11 | TC-08 |
| US-18 | System | As the system, I want to prevent duplicate alerts when a countdown is already active, so that multiple rapid fall predictions do not create conflicting incidents. | Must Have | Prevents alert storm from noisy sensor data | POST /simulate returns HTTP 409 if a DETECTED incident is active and within countdown window. Frontend disables Step/Auto-run buttons during COUNTDOWN/ALERTED. | UC-14 | TC-18 |
| US-19 | System | As the system, I want to display a clear error when the backend is unavailable, so that users know the monitoring service is offline. | Should Have | Prevents silent failure | Each frontend page checks backend health. If backend is unreachable, displays error message with instructions to restart the service. | UC-14 | TC-19 |
| US-20 | System | As the system, I want all primary interactive elements to meet WCAG 2.2 AA accessibility standards, so that the application is usable by elderly users with reduced vision or motor ability. | Must Have | Legal and ethical obligation | Colour contrast ≥ 4.5:1 for all text. All interactive elements ≥ 48px. Status communicated by colour + icon + text (not colour alone). | UC-01, UC-05 | TC-20, TC-21 |

---

## Priority Summary

| Priority | Count | Stories |
|---|---|---|
| Must Have | 12 | US-01, US-02, US-03, US-04, US-05, US-07, US-09, US-11, US-16, US-17, US-18, US-20 |
| Must for the mobile design | 1 | US-21 |
| Should Have | 6 | US-06, US-08, US-10, US-12, US-13, US-15, US-19 |
| Could Have | 1 | US-14 |
| Won't Have (this version) | — | Live notification delivery in the browser demo, multi-user accounts, GP integration |

---

## Traceability Summary

Stories link to:
- **Requirements document:** `04_Requirements_and_To_Be_Design/Requirements_Document.md` (FR-01 to FR-20, NFR-01 to NFR-10)
- **Use cases:** `04_Requirements_and_To_Be_Design/Requirements_Document.md` UC section
- **Test cases:** `09_Evaluation/Test_Cases.md`
- **HTAs:** `03_Task_Analysis/As_Is_HTA/` and `03_Task_Analysis/To_Be_HTA/`
- **Full traceability matrix:** `08_Implementation/Traceability_Matrix.md`
