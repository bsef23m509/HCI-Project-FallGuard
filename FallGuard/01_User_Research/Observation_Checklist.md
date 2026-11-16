# FallGuard — Observation Checklist

**Document:** OBS-CHECKLIST-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection with Caregiver Dashboard  
**Purpose:** Structured observation guide for HCI researcher sessions

---

## Session Information

| Field | Value |
|---|---|
| Observer ID | |
| Session ID | |
| Participant ID | |
| Date | |
| Start Time | |
| End Time | |
| Session Type | ☐ Contextual Inquiry  ☐ Think-Aloud  ☐ Naturalistic Observation |
| Location | ☐ Participant's Home  ☐ Lab  ☐ Remote (screen share) |
| Recording | ☐ Screen recorded  ☐ Audio only  ☐ Notes only |
| Consent Form Signed | ☐ Yes  ☐ No (do not proceed) |

---

## Participant Profile

| Field | Value |
|---|---|
| Age range | ☐ 60–69  ☐ 70–79  ☐ 80+  ☐ 40–59 (caregiver) |
| Role | ☐ Elderly user  ☐ Family caregiver |
| Vision aids | ☐ Glasses  ☐ No aids  ☐ Screen magnification |
| Hearing aids | ☐ Yes  ☐ No |
| Dominant hand | ☐ Right  ☐ Left |
| Devices owned | ☐ Smartphone  ☐ Tablet  ☐ Laptop/PC  ☐ Smart TV  ☐ None |
| Prior system use | ☐ First time  ☐ Used in previous session |

---

## Environment Checklist

### Physical Setup
- [ ] Participant seated comfortably at desk or table
- [ ] Screen visible without glare (adjust lighting if needed)
- [ ] Mouse or trackpad accessible
- [ ] No physical obstacles between participant and screen
- [ ] Researcher seated beside or slightly behind participant (not blocking view)
- [ ] Spare notepad and pen available for participant if needed

### Lighting
- [ ] Natural light balanced (no direct glare on screen)
- [ ] Artificial lighting adequate for participant to see keyboard/screen
- [ ] Lighting adjustable if needed (note adjustment): _______________

### Distractions
- [ ] Mobile phones silenced (researcher and participant)
- [ ] TV/radio off
- [ ] Other people not in direct view
- [ ] Pets secured if home environment
- [ ] Notifications disabled on observation device

### Technical Setup
- [ ] FallGuard backend running (http://localhost:8000/health returns ok)
- [ ] FallGuard frontend running (http://localhost:8501)
- [ ] Browser full screen or maximised
- [ ] Screen recording software active (if used)
- [ ] Internet connection stable (not required for FallGuard but note if issues arise)

---

## Technology Literacy Assessment (Pre-Task)

Observe naturally during warm-up — do not explicitly test. Rate on 1–5 scale.

| Behaviour Observed | Rating (1=Low, 5=High) | Notes |
|---|---|---|
| Navigates browser tabs independently | | |
| Uses scroll bar or scroll wheel without prompting | | |
| Clicks buttons without hesitation | | |
| Reads on-screen text independently | | |
| Verbalises confusion about interface elements | | |
| Uses keyboard shortcuts (tab, enter) | | |
| Zooms in or adjusts text size spontaneously | | |

**Overall tech literacy estimate:** ☐ 1 — Novice  ☐ 2  ☐ 3 — Moderate  ☐ 4  ☐ 5 — Proficient

---

## Natural Behaviour Observations

Record verbatim or close paraphrase. Note time of occurrence.

### Device Interaction Patterns

| Behaviour | Observed (Y/N) | Time | Notes |
|---|---|---|---|
| Leans forward to read text | | | |
| Uses finger to point at screen | | | |
| Reads aloud to themselves | | | |
| Pauses before clicking | | | |
| Looks for confirmation after clicking | | | |
| Looks away from screen mid-task | | | |
| Squints or comments on text size | | | |
| Scrolls past target element | | | |
| Double-clicks single-click targets | | | |

### Alert and Notification Reactions

| Behaviour | Observed (Y/N) | Time | Notes |
|---|---|---|---|
| Notices status change without prompting | | | |
| Looks confused by status colours | | | |
| Reads alert text before acting | | | |
| Clicks cancel/confirm immediately vs. reading first | | | |
| Expresses concern or anxiety at alert state | | | |
| Expresses relief when status returns to normal | | | |

---

## Task Observations

### ELDERLY USER TASKS (complete if participant is elderly user role)

**Task E1: Identify current monitoring status**
- Instruction given: *"Please look at the screen and tell me what you think is happening."*
- Time started: _______  Time completed: _______  Total: _______ s
- Result: ☐ Success  ☐ Partial  ☐ Failure
- Errors observed:
- Verbatim quotes:
- Observer notes:

---

**Task E2: React to an unusual movement alert (countdown state)**
- Instruction given: *"An alert has appeared. What would you do?"*
- Time started: _______  Time completed: _______  Total: _______ s
- Result: ☐ Success  ☐ Partial  ☐ Failure
- Did participant notice countdown timer without prompting? ☐ Yes  ☐ No
- Errors observed:
- Verbatim quotes:
- Observer notes:

---

**Task E3: Cancel a false alarm**
- Instruction given: *"You have just slipped but you are fine. How would you cancel the alert?"*
- Time started: _______  Time completed: _______  Total: _______ s
- Result: ☐ Success  ☐ Partial  ☐ Failure
- Found "I'm OK" button without prompting? ☐ Yes  ☐ No
- Understood two-step confirmation? ☐ Yes  ☐ No  ☐ Confused
- Verbatim quotes:
- Observer notes:

---

**Task E4: Confirm an emergency ("Get Help Now")**
- Instruction given: *"You have fallen and cannot get up. How would you call for help?"*
- Time started: _______  Time completed: _______  Total: _______ s
- Result: ☐ Success  ☐ Partial  ☐ Failure
- Found "Get Help Now" button? ☐ Yes  ☐ No
- Verbatim quotes:
- Observer notes:

---

**Task E5: Understand device status (battery / monitoring active)**
- Instruction given: *"Can you tell me whether your device is working and how much battery it has?"*
- Time started: _______  Time completed: _______  Total: _______ s
- Result: ☐ Success  ☐ Partial  ☐ Failure
- Located battery metric without prompting? ☐ Yes  ☐ No
- Verbatim quotes:
- Observer notes:

---

### CAREGIVER TASKS (complete if participant is caregiver role)

**Task C1: Check monitoring status of monitored person**
- Instruction given: *"Please open the caregiver dashboard and tell me how the person you are monitoring is doing."*
- Time started: _______  Time completed: _______  Total: _______ s
- Result: ☐ Success  ☐ Partial  ☐ Failure
- Verbatim quotes:
- Observer notes:

---

**Task C2: Find and review an active alert**
- Instruction given: *"An alert has come in. Please find it and tell me what it shows."*
- Time started: _______  Time completed: _______  Total: _______ s
- Result: ☐ Success  ☐ Partial  ☐ Failure
- Located alert card without prompting? ☐ Yes  ☐ No
- Read fall probability correctly? ☐ Yes  ☐ No  ☐ Not attempted
- Verbatim quotes:
- Observer notes:

---

**Task C3: Acknowledge an alert with a note**
- Instruction given: *"Please acknowledge this alert and add a short note about what you did."*
- Time started: _______  Time completed: _______  Total: _______ s
- Result: ☐ Success  ☐ Partial  ☐ Failure
- Found note input without prompting? ☐ Yes  ☐ No
- Errors observed:
- Verbatim quotes:
- Observer notes:

---

**Task C4: Review incident history**
- Instruction given: *"Please find the history of all past alerts."*
- Time started: _______  Time completed: _______  Total: _______ s
- Result: ☐ Success  ☐ Partial  ☐ Failure
- Navigated to Incident History page without prompting? ☐ Yes  ☐ No
- Verbatim quotes:
- Observer notes:

---

**Task C5: Check device battery status**
- Instruction given: *"Can you find out how much battery the monitored person's device has?"*
- Time started: _______  Time completed: _______  Total: _______ s
- Result: ☐ Success  ☐ Partial  ☐ Failure
- Located battery metric? ☐ Yes  ☐ No
- Verbatim quotes:
- Observer notes:

---

## Post-Task Rating Scales

Ask participant to rate each item. Observer records response.

**Elderly User Scales**

| Item | 1 (Strongly Disagree) → 5 (Strongly Agree) | Comments |
|---|---|---|
| The screen text was easy to read | | |
| I understood what the alert meant | | |
| I knew what to press to cancel the alert | | |
| I felt in control of the application | | |
| The application was easy to use overall | | |

**Caregiver Scales**

| Item | 1 (Strongly Disagree) → 5 (Strongly Agree) | Comments |
|---|---|---|
| The dashboard gave me clear information quickly | | |
| I could find the alert easily | | |
| Acknowledging the alert was straightforward | | |
| The incident history was useful | | |
| I would trust this system to notify me of real falls | | |

---

## Researcher Comments

**Key observations (summarise top 3):**

1.

2.

3.

**Unexpected behaviours noted:**

**Technical issues during session:**

**Suggested follow-up questions for analysis:**

**Overall impression of session quality:** ☐ Good  ☐ Acceptable  ☐ Poor (note reason)

---

*Observer signature: _______________________  Date: _______________*
