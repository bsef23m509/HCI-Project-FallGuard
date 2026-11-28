# FallGuard — Heuristic Evaluation Report
## Based on Nielsen's 10 Usability Heuristics

**Evaluator(s):** HCI course project team (single evaluator; double-expert method pending)  
**Date:** 2026-11-16  
**Version evaluated:** FallGuard v1.0 (multi-page Streamlit prototype)  
**Severity scale:** 0 = cosmetic, 1 = minor, 2 = moderate, 3 = major, 4 = catastrophic

---

## Summary Table

| H# | Heuristic | Rating | Severity | Key finding |
|---|---|---|---|---|
| H1 | Visibility of system status | GOOD | 0–1 | Status always visible; countdown auto-refreshes |
| H2 | Match between system and real world | GOOD | 1 | Plain language; some technical terms remain |
| H3 | User control and freedom | GOOD | 1 | 10-second cancel; caregiver acknowledge |
| H4 | Consistency and standards | GOOD | 1 | Streamlit conventions followed throughout |
| H5 | Error prevention | MODERATE | 2 | No confirmation dialog before "Get Help Now" |
| H6 | Recognition rather than recall | GOOD | 1 | Navigation always visible; history is searchable |
| H7 | Flexibility and efficiency of use | MODERATE | 2 | No keyboard shortcuts; no alert threshold adjustment |
| H8 | Aesthetic and minimalist design | GOOD | 1 | Clean; caregiver dashboard has many columns |
| H9 | Help users recognise, diagnose, recover from errors | MODERATE | 2 | Backend errors show raw messages |
| H10 | Help and documentation | GOOD | 1 | About page; inline tooltips on all controls |

**Domain-specific heuristics (healthcare safety systems):**

| H# | Heuristic | Rating | Severity | Key finding |
|---|---|---|---|---|
| H11 | Safety-critical action confirmation | POOR | 3 | "Get Help Now" triggers irreversible action without confirmation |
| H12 | Honest uncertainty communication | GOOD | 1 | The About page explains the simulated scope |

---

## Detailed Findings

### H1 — Visibility of System Status ✅ GOOD
**Principle:** Keep users informed about what is going on.

**Positive findings:**
- My Monitoring page shows current state (NORMAL/COUNTDOWN/ALERTED) on every render.
- Countdown timer auto-refreshes every 1 second; always accurate.
- Caregiver dashboard shows active alert count and device battery.
- All pages display a header identifying the current screen.

**Minor issue (Severity 1):**
- When the backend is unreachable, monitoring page shows "Connection error" but does not explain how to fix it in the error message itself (explanation is below).

**Recommendation:** Merge backend fix instructions into the error banner.

---

### H2 — Match Between System and Real World ✅ GOOD
**Principle:** Use words, phrases, and concepts familiar to the user.

**Positive findings:**
- Status labels use "All is well," "Unusual movement detected," "Alert sent to your carer" — not technical codes.
- Countdown described as "time remaining before your carer is notified" rather than "COUNTDOWN state."

**Minor issue (Severity 1):**
- "Fall probability: 0.731" is shown to the elderly user. While technically accurate, this may be confusing. Plain-language alternative: "The sensor thinks this might be a fall."
- **Technical labels (Severity 1):** The simulator should use the terms “Demo input” and “Demo classification”.

- **Recommendation:** Use plain-language event labels and keep technical details in the simulator.

---

### H3 — User Control and Freedom ✅ GOOD
**Principle:** Support undo and exit.

**Positive findings:**
- Margaret can cancel a false alarm during the 10-second demo countdown — this is a clear undo mechanism.
- Caregiver can add or omit a note; note is optional.
- Navigation between all pages is always available.

**Minor issue (Severity 1):**
- An acknowledged incident cannot be un-acknowledged. This is by design (audit trail) but should be communicated to the caregiver. Currently no tooltip explains this.

**Recommendation:** Add tooltip on Acknowledge button: "This action cannot be undone — the incident will be marked as responded."

---

### H4 — Consistency and Standards ✅ GOOD
**Principle:** Follow platform conventions.

**Positive findings:**
- Material Symbols icons used throughout; consistent icon vocabulary.
- Streamlit's native metric cards, containers, and progress bars used consistently.
- Sidebar navigation consistent across all pages.
- Colour semantics (green = safe, amber = warning, red = danger) consistent with international conventions.

**Minor issue (Severity 1):**
- "Device Simulator" page uses `st.bar_chart` which has a different visual style to `st.metric` on other pages; could feel inconsistent.

---

### H5 — Error Prevention ⚠ MODERATE (Severity 2)
**Principle:** Prevent problems from occurring.

**Issues found:**
- **"Get Help Now" button (Severity 2):** Pressing this immediately sends an emergency alert (transitions to ALERTED) with no confirmation dialog. If pressed accidentally, a false alert is sent to the caregiver and the incident cannot be cancelled by the elderly user.
- **Backend conflict (Severity 1):** If the user sends a window via the simulator while a countdown is active, the backend returns a 409 error. The error message is shown correctly, but the simulator does not disable the step button pro-actively during an active countdown.

**Recommendations:**
1. Add a one-step confirmation: "Are you sure you need help? This will alert your carer." with two buttons: "Yes, call for help" and "No, go back."
2. Disable the Step and Auto-run buttons in the simulator when monitoring status is COUNTDOWN or ALERTED.

---

### H6 — Recognition Rather Than Recall ✅ GOOD
**Principle:** Minimise the user's memory load.

**Positive findings:**
- Navigation sidebar always visible; no need to remember how to get to a page.
- Incident history is searchable and filterable; no need to remember past events.
- Status is shown in full text at the top of each relevant page.
- Caregiver dashboard shows all relevant incident context in one card; no drilling into sub-menus.

---

### H7 — Flexibility and Efficiency of Use ⚠ MODERATE (Severity 2)
**Principle:** Provide accelerators for expert users.

**Issues found:**
- **No keyboard shortcuts:** Expert caregivers cannot acknowledge an alert with a hotkey.
- **No alert threshold control:** Users cannot adjust the fall probability threshold (default 0.5); lowering it would increase sensitivity and reduce missed falls.
- **No batch simulator control:** Simulator requires manual step or slow auto-advance; no way to jump to known fall windows.

**Recommendations:**
1. Add keyboard shortcut documentation to the About page.
2. Add threshold slider to About/settings (admin only).
3. Add "Jump to next fall window" button in simulator.

---

### H8 — Aesthetic and Minimalist Design ✅ GOOD
**Principle:** Avoid irrelevant information.

**Positive findings:**
- My Monitoring page shows only what is needed for the current state; no extraneous controls.
- Status banner takes full available width; maximises salience.

**Minor issue (Severity 1):**
- Caregiver dashboard KPI row contains 5 metrics in a horizontal container; on a narrow screen (mobile) this may overflow or wrap awkwardly. Test on 375px width viewport needed.

---

### H9 — Error Recognition, Diagnosis and Recovery ⚠ MODERATE (Severity 2)
**Principle:** Error messages should be expressed in plain language.

**Issues found:**
- **Raw HTTP errors (Severity 2):** When an API call fails, the frontend shows the raw backend error string (e.g., "422 Unprocessable Entity: detail=window_index 99999 is out of range (max 56651)"). This is not user-friendly.
- **Fragment crash recovery (Severity 2):** If the monitoring fragment throws an unhandled exception, Streamlit shows a full stack trace on the elderly user's screen. This is confusing and alarming.

**Recommendations:**
1. Wrap all API calls in friendly error display: "Something went wrong — please refresh the page or contact support."
2. Add try/except around fragment body with graceful fallback message.

---

### H10 — Help and Documentation ✅ GOOD
**Principle:** Provide help documentation.

**Positive findings:**
- About & Model page explains the entire system, model limitations, and dataset.
- Tooltips on all metric cards and buttons (using `help=` parameter).
- User Manual at `10_User_Manual/User_Manual.md`.
- Academic disclaimer on About page and in Incident History.

**Minor issue (Severity 1):**
- Help is entirely text-based. A short onboarding flow or first-use tooltip tour would significantly improve learnability for elderly users.

---

### H11 — Supplementary safety-critical action check 🔴 POOR (Severity 3)
**Domain-specific heuristic:** Irreversible actions in safety-critical systems must require explicit confirmation.

**Issue:** "Get Help Now" is an irreversible action (once confirmed, the incident becomes ALERTED and cannot be cancelled by the elderly user). Pressing it accidentally — especially likely during a stumble when hands are unsteady — creates a false alert that the caregiver must resolve, potentially causing unnecessary distress and "cry-wolf" effects that reduce trust in future alerts.

**Recommendation (Must fix):** Add a full-screen confirmation screen before transitioning to ALERTED:
```
⚠ Are you sure you need help?
Pressing "Yes" will immediately notify your carer.

[Yes — notify my carer]   [No — go back]
```
Both buttons must be large (≥ 56px), clearly labelled, and have contrasting colours.

---

### H12 — Supplementary scope communication check ✅ GOOD
**Domain-specific heuristic:** Healthcare systems must accurately represent the confidence and limitations of automated decisions.

**Positive findings:**
- Fall probability displayed on every incident card and in the monitoring status strip.
- About explains the prototype’s simulation scope and the role of the demo classifier.
- Incident History shows the status, timing, cancellation flag and any caregiver note.
- Academic disclaimer prominent on multiple pages.

---

## Prioritised Recommendations

| Priority | Finding | Heuristic | Severity | Recommendation |
|---|---|---|---|---|
| 1 | "Get Help Now" has no confirmation | H11 | 3 | Add two-step confirmation screen |
| 2 | Fragment exceptions show stack traces | H9 | 2 | Add try/except with graceful message |
| 3 | Simulator does not disable during alert | H5 | 2 | Disable step/auto-run when alert active |
| 4 | "Fall probability" jargon in elderly view | H2 | 2 | Replace with "sensor confidence" |
| 5 | No confirmation dialog on acknowledge | H3 | 1 | Add tooltip explaining action is permanent |
| 6 | Technical jargon in simulator | H2 | 1 | Use "Demo input" and "Demo classification" |
| 7 | Backend errors show raw strings | H9 | 2 | Wrap errors in friendly user messages |
| 8 | KPI row overflow on narrow screens | H8 | 1 | Test and fix mobile layout |

---

## Overall Assessment

The desktop browser now uses two-step emergency confirmation, which addresses the original single-press finding. The physical watch concept uses a single cancellation action and automatic escalation. Further design inspection should check the watch instruction, the countdown and the caregiver acknowledgement feedback.

**Estimated SUS score (pre-testing prediction):** 68–74 (marginal to good)  
**Primary barrier to higher score:** "Get Help Now" irreversibility; raw error messages.

## Watch and mobile inspection criteria

| Heuristic | Watch concept | Caregiver phone concept |
|---|---|---|
| Visibility of system status | A vibration cue and visible timer signal the pending alert. | The alert stays prominent until acknowledged, then shows a confirmation. |
| User control and freedom | One clearly signposted physical button cancels the pending alert. | The caregiver can acknowledge the event and review the incident history. |
| Recognition rather than recall | The cancellation instruction stays on the alert screen. | Event time, status and the primary action appear together. |
| Aesthetic and minimalist design | Clock and alert are the two watch screens. | Active alert precedes device status and recent incidents. |
