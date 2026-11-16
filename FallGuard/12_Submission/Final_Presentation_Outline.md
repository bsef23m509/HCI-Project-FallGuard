# FallGuard — Final Presentation Outline
## ~14 Slides · ~10–15 Minutes

> **Note:** This is the content outline for `Final_Presentation.pptx`.
> A PPTX file requires Microsoft PowerPoint or a compatible tool to generate.
> The slide content below is fully ready to paste into any presentation tool.

---

## Slide 1 — Title

**FallGuard**
*Wearable-Based Fall Detection with Caregiver Dashboard*

M. Adil Nadeem (BSEF23M509) · HCI · Dr. Mudassira Arshad
November 2025

---

## Slide 2 — The Problem

**Falls are the leading cause of injury in adults over 65**

- 1 in 3 adults aged 65+ falls each year (Rubenstein, 2006)
- Many falls at home go undetected for hours
- Elderly people living alone have no immediate way to alert caregivers
- Existing solutions: expensive, limited, or cumbersome

**Research gap:** Lightweight, accessible, real-time monitoring with false alarm control

---

## Slide 3 — Project Goals

1. Build a wearable fall detection simulation using real accelerometer dataset (SisFall)
2. Train an interpretable Logistic Regression classifier
3. Design an **accessible** elderly monitoring interface (WCAG 2.2 AA)
4. Design a **caregiver dashboard** with alert management
5. Apply complete HCI methodology: research → design → prototype → evaluate

---

## Slide 4 — Target Users

**Two Primary Personas**

| | Margaret Chen | David Chen |
|---|---|---|
| Age | 74 | 48 |
| Role | Monitored person | Caregiver (son) |
| Lives | Alone at home | Nearby, works full-time |
| Tech literacy | Low — landline user | Moderate — smartphone |
| Key need | Simple, non-anxious monitoring | Quick alert visibility and control |
| Key fear | False alarms embarrassing family | Missing a real fall |

---

## Slide 5 — HCI Research Methodology

**Phase 1: User Research** *(Instruments prepared; sessions pending)*

- Semi-structured interviews planned for 8–10 participants
- Observation checklist, consent form, interview notes template prepared
- Findings will inform design iterations

**What informed provisional design:**
- Literature review: related systems (Apple Watch Fall Detection, Life Alert, academic ML systems)
- Domain knowledge + persona development
- As-is journey analysis revealed pain points

---

## Slide 6 — Empathy Maps & Personas

**Key insights driving design decisions:**

Margaret's pains: *"I don't want to bother David unless it's serious"* · Alert fatigue · Confusion with technology
Margaret's needs: One-button interaction · Large, clear status · Simple language

David's pains: *"I worry about Mum all day"* · Lack of visibility · Hard to tell if alert is real
David's needs: Immediate alert notification · Incident history · Acknowledge + note system

**→ Design principle: False alarm control is as important as fall detection**

---

## Slide 7 — As-Is vs To-Be Journey Maps

**As-Is pain points (without FallGuard):**
- Margaret falls → lies on floor → waits → hopes someone notices → 20–60 min response time
- David has no visibility → reactive, not proactive → guilt after incidents

**To-Be improvements (with FallGuard):**
- Automatic detection → 10-second self-cancel window → caregiver alert
- David sees live status, receives immediate notification, acknowledges from anywhere
- Reduction from 7 manual steps to 2 steps for Margaret

---

## Slide 8 — Requirements & Design

**32 functional requirements, 10 non-functional requirements (MoSCoW)**

Top Must-Have requirements:
- FR-01: Real-time fall detection via ML classification
- FR-05: 10-second cancellation countdown (false alarm prevention)
- FR-08: Caregiver notification on alert
- FR-10: Incident history with caregiver notes
- NFR-01: WCAG 2.2 AA accessibility (contrast, text size, touch targets)

**Interaction design artifacts:**
- 3 user flows · State Transition Network (5 states, 8 transitions) · 10 wireframe screens

---

## Slide 9 — System Architecture

```
SisFall Dataset → ML Pipeline (Scikit-learn) → Joblib Model
                                                      ↓
Sensor Simulation ───────────────────────────→ FastAPI Backend
                                               (Python, SQLite)
                                                      ↓
                                           Streamlit Frontend
                                          /                   \
                              Elderly Monitoring      Caregiver Dashboard
```

**Technology stack:** Python 3.11 · Scikit-learn · FastAPI · SQLite · Streamlit 1.67

---

## Slide 10 — Logistic Regression Model

**Dataset:** SisFall Enhanced — 56,651 test windows, binary labels (fall / non_fall)
**Features:** 16 statistical features per 512-sample window (mean, std, RMS, energy, skewness, kurtosis, IQR, zero-crossing rate…)
**Model:** Logistic Regression · class_weight='balanced' · StandardScaler · solver='lbfgs'

| Metric | Score |
|---|---|
| Test Accuracy | 55.1% |
| ROC-AUC | 0.531 |
| Fall Recall | 41.9% |
| Non-Fall Precision | 57.8% |

> ⚠️ **Academic honesty:** Near-chance performance. Raw sensor channels unavailable;
> pre-processed 1D signal limits feature quality. Disclosed in-app.

---

## Slide 11 — Working Prototype: Elderly Interface

**[Screenshot: My Monitoring — Normal State]**

Design decisions:
- Status communicated by **colour + icon + text** (never colour alone — WCAG 1.4.1)
- 2.4rem heading, 1.3rem body — WCAG 1.4.4 Resize Text
- Touch targets ≥ 48px — WCAG 2.5.5
- Two-step confirmation for irreversible "Get Help Now" (Heuristic H11)
- Auto-refresh every 1 second via `@st.fragment(run_every=1)`

**[Screenshot: My Monitoring — Countdown State]**
- Orange/amber warning banner
- 10-second progress bar
- Cancel and Confirm buttons prominent

---

## Slide 12 — Working Prototype: Caregiver Dashboard

**[Screenshot: Caregiver Dashboard — Active Alert]**

- Live KPI strip: active alerts, today's incidents, response rate, device battery
- Alert card: timestamp, fall probability, action buttons
- Acknowledge with optional note (preserved in incident history)
- Fragment-based auto-refresh every 5 seconds

**[Screenshot: Incident History]**

- Full filterable incident log
- Fall probability as progress bar column
- Caregiver note column

---

## Slide 13 — Usability Heuristic Evaluation

| Heuristic | Severity | Issue | Fix Applied |
|---|---|---|---|
| H11 — Error prevention | 3 (Major) | Confirm emergency button too easy to tap | Two-step confirmation dialog |
| H1 — System visibility | 2 | No visible countdown progress | 10-second progress bar added |
| H6 — Recognition over recall | 2 | Status labels unclear to elderly | Large coloured banner + plain language |
| H8 — Aesthetic & minimal | 1 | Ground truth shown to caregiver | Removed from non-simulator views |

**WCAG 2.2 AA assessment:** Contrast 4.5:1+ ✓ | Text scaling ✓ | Touch targets ✓ | Colour not sole indicator ✓

---

## Slide 14 — Evaluation Methodology

**Usability evaluation plan prepared; sessions pending:**

- 10–14 participants: 5–7 elderly (60+), 5–7 caregivers
- Think-aloud protocol + System Usability Scale (SUS)
- 5 tasks per group derived from HTAs
- Target SUS score: ≥ 68 (above average)

**Tests completed (technical):**
- 15 backend API test cases ✓
- End-to-end fall detection flow ✓
- False alarm cancellation ✓
- Auto-escalation on countdown expiry ✓

---

## Slide 15 — Limitations & Future Work

**Current limitations:**
- Model accuracy near chance (55.1%) — raw sensor data unavailable
- Simulated hardware only — no physical wearable
- Participant evaluation pending
- Windows-only tested

**Future work:**
- Raw sensor access + CNN-based classifier
- Physical hardware integration (ESP32 + IMU)
- Mobile app (caregiver push notifications)
- Real usability evaluation with participants
- Cloud deployment + multi-resident support

---

## Slide 16 — Conclusion

**What was achieved:**
- Complete working prototype: ML → Backend → Frontend → Alert flow
- Full HCI artefact set: research instruments, personas, journey maps, HTAs, requirements, wireframes, usability evaluation
- Honest, transparent academic approach — model limitations fully disclosed

**Key learning:**
> HCI methodology is not documentation overhead — it changed what was built.
> The two-step false alarm cancellation came directly from Margaret's persona pain points.

**Repository:** `E:\University\HCI\project\FallGuard\`
**Run:** `uvicorn backend.main:app --port 8000` + `streamlit run frontend/app.py`

---

*Present with actual screenshots of the running application.*
*Demo: Device Simulator → Auto-run → Fall detected → My Monitoring auto-switches → 10s countdown → Cancel or let expire → Caregiver Dashboard → Acknowledge*
