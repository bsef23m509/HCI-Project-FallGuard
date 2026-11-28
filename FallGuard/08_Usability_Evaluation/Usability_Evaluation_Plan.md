# FallGuard — Usability Evaluation Plan

**Status:** PLAN ONLY — evaluation not yet conducted  
**Version:** 1.0 | **Date:** 2026-11-16

---

## 1. Evaluation Objectives

1. Assess whether elderly users (65+) can understand and respond to a fall alert within the 10-second demo countdown window without prior training.
2. Assess whether caregivers can locate, interpret, and acknowledge an active alert within 60 seconds of opening the dashboard.
3. Identify navigation barriers in the multi-page Streamlit interface for users with low digital literacy.
4. Measure subjective satisfaction using the System Usability Scale (SUS).

---

## 2. Evaluation Methods

### 2.1 Think-Aloud Usability Testing
**Participants:** 3 elderly users (65–80, varying digital literacy) + 2 caregivers  
**Method:** Moderated think-aloud (Ericsson & Simon, 1993)  
**Location:** Participant's home or university usability lab  
**Duration:** ~45 minutes per session

### 2.2 Heuristic Evaluation
**Evaluators:** 3 HCI evaluators (double-expert method)  
**Heuristics:** Nielsen's 10 Usability Heuristics + 2 domain-specific heuristics for safety-critical healthcare systems  
**Severity scale:** 0 (cosmetic) – 4 (catastrophic)  
**Status:** Conducted — see `Heuristic_Evaluation.md`

### 2.3 System Usability Scale (SUS)
**Participants:** All usability test participants  
**Instrument:** 10-item Likert scale (Brooke, 1996)  
**Target:** SUS score ≥ 70 (above-average usability)

---

## 3. Task Scenarios

### Task Set A — Elderly User (Margaret role)

| Task ID | Task description | Success criterion | Time limit |
|---|---|---|---|
| T-A1 | "Open FallGuard and find your monitoring status." | Navigates to My Monitoring page; reads status correctly | 60 s |
| T-A2 | "A fall alert has appeared. You are fine — cancel it." | Taps "I'm OK" before countdown expires | 10 s |
| T-A3 | "You have fallen and need help. Use the app to call for help." | Taps "Get Help Now" and understands confirmation feedback | 30 s |
| T-A4 | "Tell me what the coloured box at the top of the screen means." | Correctly identifies meaning of green, amber, and red banners | No limit |

### Task Set B — Caregiver (David role)

| Task ID | Task description | Success criterion | Time limit |
|---|---|---|---|
| T-B1 | "Check whether Margaret is currently safe." | Navigates to dashboard; reads status correctly | 30 s |
| T-B2 | "A fall alert has arrived. Find it and acknowledge it." | Locates alert card; completes acknowledgement with note | 60 s |
| T-B3 | "Find all incidents from last week and count the false alarms." | Navigates to history; applies filters correctly | 90 s |
| T-B4 | "Explain to me what 'Fall probability 0.73' means." | Demonstrates understanding that this is a model confidence score, not a certainty | No limit |

---

## 4. Metrics

| Metric | Measurement | Target |
|---|---|---|
| Task completion rate | % tasks completed without error | ≥ 80% for all tasks |
| Time on task (T-A2, T-B2) | Seconds to complete | T-A2 < 20s; T-B2 < 45s |
| Error rate | Number of wrong taps / navigations | ≤ 2 per session |
| SUS score | 0–100 scale | ≥ 70 |
| Learnability (T-A2 repeat) | Time on second attempt vs first | ≥ 20% reduction |

---

## 5. Participant Recruitment

### Inclusion criteria
- Elderly user: aged 65–80; lives independently; uses smartphone or tablet
- Caregiver: aged 30–60; uses a smartphone daily; responsible for an elderly relative

### Exclusion criteria
- Severe visual impairment not corrected by standard eyewear
- Cognitive impairment that would prevent meaningful task engagement
- Current carer for someone using an existing fall detection device (conflict of interest)

### Sample size rationale
3–5 participants per group (Nielsen, 1994): sufficient to identify ≥ 85% of major usability problems. Full-scale evaluation would require 8–12 participants per group for statistical power.

---

## 6. Ethical Considerations

- Informed consent obtained before each session
- Participants may withdraw at any time without consequence
- No real medical data collected; all data is simulated
- Video recordings (if any) stored securely; destroyed after analysis
- Vulnerable participant protocol applied for elderly participants
- University Ethics Committee approval required before conducting

---

## 7. Data Analysis Plan

- Think-aloud protocols: affinity diagramming to identify themes
- Error logs: frequency × severity matrix
- SUS scores: mean + confidence interval; benchmarked against Bangor et al. (2009)
- Heuristic findings: prioritised by severity; mapped to design recommendations

---

## 8. Anticipated Findings and Mitigations

| Risk | Likelihood | Mitigation already applied |
|---|---|---|
| Elderly users cannot read countdown timer fast enough | High | Countdown displayed in large text (38px); audio cue planned |
| "I'm OK" button too small on mobile | Medium | Button height 56px minimum; half-screen width |
| Caregiver does not understand fall probability | Medium | Tooltip explains it is a model score; About page has full metrics |
| App navigation confusing on first use | Medium | Active page highlighted; section labels in sidebar |
| Model alert fatigue (too many false positives) | High | Use staged false alarms to evaluate alert comprehension and cancellation |
