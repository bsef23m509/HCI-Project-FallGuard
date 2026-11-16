# FallGuard — Submission Checklist

**Document:** SUBMIT-CHECK-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Date:** November 2026  
**Instructions:** Complete every checkbox before submitting. Do not submit until all mandatory items are checked.

---

## 1. Working Application

| # | Item | Status | Notes |
|---|---|---|---|
| 1.1 | Backend starts with `uvicorn backend.main:app --port 8000` without errors | ☐ | |
| 1.2 | Frontend starts with `streamlit run frontend/app.py` without errors | ☐ | |
| 1.3 | My Monitoring page loads and shows green "All is well" status | ☐ | |
| 1.4 | Device Simulator loads and shows Step 0 / 30 | ☐ | |
| 1.5 | Auto-run correctly advances through demo windows | ☐ | |
| 1.6 | Fall detection triggers amber countdown banner on monitoring page | ☐ | |
| 1.7 | Auto-navigation from simulator to monitoring page works on fall | ☐ | |
| 1.8 | "I'm OK" button cancels alert and returns to green status | ☐ | |
| 1.9 | "Get Help Now" triggers two-step confirmation dialog | ☐ | |
| 1.10 | Countdown auto-escalates to ALERTED after 10 seconds with no action | ☐ | |
| 1.11 | Caregiver Dashboard shows active alert with red border | ☐ | |
| 1.12 | Acknowledge with note works; note echoed in success message | ☐ | |
| 1.13 | Incident History table loads and shows all incidents | ☐ | |
| 1.14 | History filter controls work (status, false alarm) | ☐ | |
| 1.15 | Ground truth does NOT appear on Monitoring, Caregiver, or History pages | ☐ | |
| 1.16 | Ground truth DOES appear on Device Simulator (labels and results table) | ☐ | |
| 1.17 | About page shows model disclaimer and correct metrics (55.1%, 0.531) | ☐ | |

---

## 2. ML Pipeline

| # | Item | Status | Notes |
|---|---|---|---|
| 2.1 | `fall_detection/models/fall_detection_pipeline.joblib` exists | ☐ | |
| 2.2 | `fall_detection/models/training_metrics.json` exists with correct metrics | ☐ | |
| 2.3 | `fall_detection/src/train.py` runs without error on clean environment | ☐ | |
| 2.4 | Model uses Logistic Regression (confirmed in joblib, not NN or RF) | ☐ | |
| 2.5 | Test accuracy ≥ 50% (acceptable for imbalanced binary dataset) | ☐ | Actual: 55.1% |
| 2.6 | Dataset source (SisFall Enhanced) documented in README | ☐ | |

---

## 3. User Research Documents (`01_User_Research/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 3.1 | `Research_Plan.md` — research questions, methods, participant criteria | ☐ | |
| 3.2 | `Interview_Guide.md` — interview questions per persona | ☐ | |
| 3.3 | `Observation_Checklist.md` — session observation template | ☐ | |
| 3.4 | `Participant_Consent_Form.md` — consent form with ethics info | ☐ | |
| 3.5 | `Interview_Notes_Template.md` — post-session notes template | ☐ | |
| 3.6 | `Research_Findings_Template.md` — affinity diagram and findings template | ☐ | |

---

## 4. HCI Analysis Documents (`02_HCI_Analysis/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 4.1 | `Empathy_Maps/Empathy_Map_Margaret.md` | ☐ | |
| 4.2 | `Empathy_Maps/Empathy_Map_David.md` | ☐ | |
| 4.3 | `Personas/Persona_Margaret.md` | ☐ | |
| 4.4 | `Personas/Persona_David.md` | ☐ | |
| 4.5 | `Problem_Statement.md` | ☐ | |
| 4.6 | `Journey_Maps/Journey_Map_Margaret_AsIs.md` | ☐ | |
| 4.7 | `Journey_Maps/Journey_Map_David_AsIs.md` | ☐ | |
| 4.8 | `Journey_Maps/Journey_Map_Margaret_ToBe.md` | ☐ | |
| 4.9 | `Journey_Maps/Journey_Map_David_ToBe.md` | ☐ | |

---

## 5. Task Analysis Documents (`03_Task_Analysis/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 5.1 | `As_Is_HTA/HTA_Margaret_AsIs.md` | ☐ | |
| 5.2 | `As_Is_HTA/HTA_David_AsIs.md` | ☐ | |
| 5.3 | `To_Be_HTA/HTA_Margaret_ToBe.md` | ☐ | |
| 5.4 | `To_Be_HTA/HTA_David_ToBe.md` | ☐ | |

---

## 6. Requirements Documents (`04_Requirements_and_To_Be_Design/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 6.1 | `SRS.md` — Software Requirements Specification with FR/NFR/UC IDs | ☐ | |
| 6.2 | `User_Stories.md` — US-01 to US-20 with MoSCoW, acceptance criteria | ☐ | |

---

## 7. Interaction Design Documents (`05_Interaction_Design/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 7.1 | `User_Flows.md` — flowcharts for key scenarios | ☐ | |
| 7.2 | `STN.md` — State Transition Networks for alert state machine | ☐ | |

---

## 8. Prototype Documents (`06_Prototypes/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 8.1 | `Low_Fidelity/Wireframes_LowFi.md` — ASCII wireframes for 10 screens | ☐ | |
| 8.2 | `High_Fidelity/Prototype_Specs.md` — exact colour/font/spacing specs | ☐ | |
| 8.3 | `Design_System/Design_System.md` — colour tokens, typography, components | ☐ | |

---

## 9. Architecture Documents (`07_System_Architecture/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 9.1 | `Architecture_Diagrams.md` — 5 Mermaid diagrams | ☐ | |

---

## 10. Usability Evaluation Documents (`08_Usability_Evaluation/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 10.1 | `Heuristic_Evaluation.md` — Nielsen's 10 heuristics, 8 findings | ☐ | |
| 10.2 | `WCAG_Compliance.md` — WCAG 2.2 AA checklist | ☐ | |

---

## 11. Implementation Documents (`08_Implementation/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 11.1 | `Traceability_Matrix.md` — 15-row research-to-implementation matrix | ☐ | |
| 11.2 | `Jira/jira_epics.csv` — EPIC-01 to EPIC-09 | ☐ | |
| 11.3 | `Jira/jira_issues.csv` — FG-001 to FG-040 | ☐ | |
| 11.4 | `Jira/jira_import_guide.md` — import instructions | ☐ | |

---

## 12. Evaluation Documents (`09_Evaluation/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 12.1 | `Evaluation_Plan.md` — objectives, RQs, tasks, procedure | ☐ | |
| 12.2 | `Test_Plan.md` — TC-01 to TC-25 | ☐ | |
| 12.3 | `SUS_Questionnaire.md` — questionnaire with scoring instructions | ☐ | |
| 12.4 | `Participant_Results_Template.md` — results template | ☐ | |
| 12.5 | `Evaluation_Report_Template.md` — report template | ☐ | |

---

## 13. User Manual (`10_User_Manual/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 13.1 | `User_Manual_Margaret.md` — elderly user guide | ☐ | |
| 13.2 | `User_Manual_David.md` — caregiver guide | ☐ | |

---

## 14. Presentation (`11_Presentation/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 14.1 | Presentation slides created (PowerPoint, PDF, or Google Slides) | ☐ | |
| 14.2 | Slides cover: problem, personas, journey map, design, demo, evaluation | ☐ | |
| 14.3 | Slides do not exceed maximum time limit (check brief) | ☐ | |

---

## 15. Final Report (`11_Final_Report/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 15.1 | `Final_Report.md` — comprehensive project report | ☐ | |
| 15.2 | Report covers all required sections per prompt PART 13.3 | ☐ | |
| 15.3 | Model metrics in report match actual `training_metrics.json` values | ☐ | |
| 15.4 | Report word count is within submission guidelines | ☐ | |

---

## 16. Submission Documents (`12_Submission/`)

| # | Item | Status | Notes |
|---|---|---|---|
| 16.1 | `Demo_Video_Script.md` — 10-scene narrated script | ☐ | |
| 16.2 | `AI_Usage_and_Prompts.md` — full AI usage disclosure | ☐ | |
| 16.3 | `Submission_Checklist.md` — this document | ☐ | |
| 16.4 | Demo video recorded (`FallGuard_Demo_v1.mp4`) | ☐ | |
| 16.5 | Demo video is 3–5 minutes duration | ☐ | |
| 16.6 | Demo video exported as MP4, H.264, 1080p | ☐ | |
| 16.7 | Demo video has captions for accessibility | ☐ | |

---

## 17. Root-Level Files

| # | Item | Status | Notes |
|---|---|---|---|
| 17.1 | `README.md` — project overview, setup instructions, run commands | ☐ | |
| 17.2 | `requirements.txt` — all Python dependencies pinned to versions | ☐ | |
| 17.3 | `PROJECT_COMPLETION_REPORT.md` — updated with actual metrics | ☐ | |
| 17.4 | `.gitignore` exists and excludes `fallguard.db`, `*.joblib`, `__pycache__` | ☐ | |

---

## 18. Final Validation

| # | Item | Status | Notes |
|---|---|---|---|
| 18.1 | Full demo walkthrough completed end-to-end without errors | ☐ | |
| 18.2 | All [PENDING] sections in documents are either filled or explicitly noted as requiring real participant data | ☐ | |
| 18.3 | No hardcoded absolute paths that only work on developer's machine | ☐ | |
| 18.4 | All model metrics in documents match `training_metrics.json` (55.1%, 0.531, 41.9%) | ☐ | |
| 18.5 | Ground truth is hidden from all non-simulator pages | ☐ | |
| 18.6 | AI usage document is complete and honest | ☐ | |
| 18.7 | Submission package zipped and named per brief requirements | ☐ | |
| 18.8 | Submission uploaded before deadline | ☐ | Deadline: [CHECK BRIEF] |

---

## Run Commands Reference

```bash
# Install dependencies
cd E:\University\HCI\project\FallGuard
..\.venv\Scripts\pip install -r requirements.txt

# Train the model (only needed once)
..\.venv\Scripts\python fall_detection/src/train.py

# Start backend
..\.venv\Scripts\python -m uvicorn backend.main:app --port 8000 --reload

# Start frontend (new terminal)
..\.venv\Scripts\streamlit run frontend/app.py --server.port 8501

# Open browser
http://localhost:8501
```

---

*Checklist completed by: _______________  Date: _______________*
