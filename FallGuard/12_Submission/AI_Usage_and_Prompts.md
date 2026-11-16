# FallGuard — AI Usage and Prompts Documentation

**Document:** AI-USAGE-v2.0  
**Project:** FallGuard — Wearable-Based Fall Detection with Caregiver Dashboard  
**Date:** November 2025  
**Required by:** PART 13.7 of the project brief

---

## 1. Overview and Honest Disclosure

**This project was developed almost entirely with the assistance of AI (Claude Code, powered by claude-sonnet-4-6 by Anthropic).** The student's role was:

- Providing the project brief and requirements
- Directing the AI to build specific features
- Reviewing and testing the working application
- Providing feedback on usability (e.g., "the simulator is too slow", "50k+ windows is not usable for a demo", "trigger monitoring page automatically on fall")
- Making design decisions in response to AI output

**What was NOT done by real participants:**
- No real user interviews were conducted
- No real observation sessions took place
- No real usability evaluation sessions were conducted with participants
- Empathy maps, personas, journey maps, and HTAs are based on AI-generated provisional content derived from published literature and domain knowledge — not real interview data
- Usability evaluation results are pending — only the instruments and templates were created

This is an important distinction. All documents clearly mark sections requiring real participant data as `[PENDING]`.

---

## 2. AI Tool Used

| Attribute | Value |
|---|---|
| Tool | Claude Code (CLI) |
| Model | claude-sonnet-4-6 (Anthropic) |
| Interface | Terminal / CLI in Windows |
| Session type | Multi-turn conversation with context |
| Files generated | ~51 markdown documents, 2 Jira CSVs, 1 Figma tokens JSON, all Python source code |

---

## 3. What the AI Did

### 3.1 Machine Learning Pipeline
- Inspected the provided Kaggle notebook and SisFall Enhanced dataset
- Designed the Logistic Regression training pipeline
- Wrote `data_loader.py`, `preprocessing.py`, `feature_extraction.py`, `train.py`, `inference.py`
- Selected 16 statistical features from the available 1D pre-processed signal
- Trained the model and reported actual results (55.1% accuracy, 0.531 ROC-AUC)
- Exported the pipeline to Joblib + metadata.json

### 3.2 Backend (FastAPI)
- Designed the full API architecture
- Wrote all backend code: `main.py`, `routes.py`, `inference_service.py`, `alert_service.py`, `data_service.py`, database models and schema
- Implemented the alert state machine (DETECTED → COUNTDOWN → ALERTED/CANCELLED/CONFIRMED → ACKNOWLEDGED/NO_RESPONSE)
- Added server-side 10-second countdown with auto-escalation
- Added `lru_cache` for dataset loading (prevents reloading 116 MB on every request)
- Added the `/simulate/demo-windows` endpoint with 30 curated windows

### 3.3 Frontend (Streamlit)
- Designed and built the multi-page Streamlit application
- Wrote all frontend code: `app.py`, `monitoring.py`, `caregiver.py`, `history.py`, `simulator.py`, `about.py`, `_api.py`
- Implemented `@st.fragment(run_every=N)` for live auto-refresh without `while` loops
- Implemented auto-navigation from simulator to monitoring page on fall detection
- Fixed two runtime errors (NoneType replace, integer str accessor)
- Applied accessibility CSS (large text, high-contrast status banners, WCAG 2.2 AA)

### 3.4 HCI Documentation
- Created all research instruments (not from real research — AI-generated templates)
- Created empathy maps, personas, journey maps (AI-generated provisional content)
- Created requirements document, user stories, use cases
- Created wireframes, STNs, user flows, design system, prototype specs
- Created architecture diagrams, traceability matrix
- Created all evaluation instruments and templates
- Wrote the Final Report (~6,000 words)
- Wrote the User Manual, Submission Checklist, Demo Video Script

---

## 4. The Master Prompt

The project was initiated with a comprehensive master prompt (`prompt.txt` in the project root). It contained 17 parts:

1. Role and objective (multidisciplinary team)
2. Project overview and scenario
3. User groups (elderly person + family caregiver)
4. Implementation constraints (simulation, no hardware)
5. Reference materials and dataset inspection
6. Dataset labels (binary: fall / non_fall)
7. Machine Learning: Logistic Regression specification
8. HCI user research methodology
9. Requirements engineering
10. Task models and journey maps
11. Interaction design (user flows → STNs → wireframes → prototype)
12. System architecture and application
13. HCI-to-implementation traceability
14. Jira and agile development
15. Evaluation and testing
16. Final submission documents
17. Final completion report and submission checklist

---

## 5. Example Prompts Used During Development

These are representative prompts that were actually used (paraphrased where long):

**Dataset inspection:**
> "Read the Kaggle notebook and SisFall Enhanced dataset. Tell me what sensor data is available, what labels exist, and what preprocessing has already been done. Don't assume — inspect the actual binary files."

**ML pipeline:**
> "Build a Logistic Regression classifier for fall detection using the SisFall Enhanced data. Use the x_train_3, x_val_3, x_test_3 binary files. Extract 16 statistical features. Use StandardScaler + LogisticRegression with class_weight=balanced. Report actual metrics."

**Frontend redesign:**
> "Redesign the frontend as a proper multi-page Streamlit app using st.navigation with app_pages/ folder. Three distinct interfaces: elderly monitoring (large accessible UI, server-side countdown), caregiver dashboard (live KPIs, acknowledgement), device simulator (test-set replay). No while loops or time.sleep + st.rerun patterns."

**Usability fix — slider:**
> "The frontend is running on http://localhost:8501. It is not going how I want it to. Firstly there are 50k+ in val dataset so reduce the steps and the solution is not usable."

**Speed + auto-navigation fix:**
> "First of all, I don't like that it's very slow and I want it to trigger to my monitoring page automatically if fall detected in simulation."

**Ground truth removal:**
> "Don't show ground truth anywhere other than Device Simulator as it is showing real world environment. Also reduce auto help sending time to tell false alarm to 10 sec to showcase better in demo. Also show note written by caregiver when acknowledging."

**Documentation generation:**
> "Read the prompt.txt and complete all the documents and deliverables and everything that you still haven't done."

**Debugging (NoneType error):**
> "Errors in frontend: AttributeError: 'NoneType' object has no attribute 'replace' in monitoring.py line 164 / AttributeError: Can only use .str accessor with string values, not integer in simulator.py line 106"

---

## 6. What the Student Reviewed and Modified

| Activity | Student action |
|---|---|
| Running the application | Student tested the working prototype in browser |
| Identifying usability issues | "Too slow", "50k windows unusable", "no auto-navigate" — real usability feedback |
| Design direction | Chose to remove ground truth from non-simulator pages |
| Countdown duration | Requested 10 seconds (down from 30) for demo |
| Caregiver note visibility | Requested note to show when caregiver acknowledges |
| AI usage | Directed the AI throughout; reviewed output at key milestones |

---

## 7. Files Created by AI vs Existing Resources

| Source | Files |
|---|---|
| Provided by instructor | `notebook1461b12b5c.ipynb` (Kaggle notebook), SisFall Enhanced dataset binary files |
| Generated by AI (code) | All `.py` files in `fall_detection/src/`, `backend/`, `frontend/` |
| Generated by AI (models) | `fall_detection/models/fall_detection_pipeline.joblib`, `metadata.json` |
| Generated by AI (documents) | All `.md` files in `01_User_Research/` through `12_Submission/` |
| Generated by AI (data) | `figma_tokens.json`, `jira_epics.csv`, `jira_issues_import.csv` |
| Human-verified | Model evaluation metrics (ran `train.py`; actual numbers confirmed) |
| Human-verified | Application works end-to-end (tested in browser) |
| Pending human input | Real participant interviews, observation sessions, usability evaluation |

---

## 8. Academic Integrity Statement

This project uses AI-assisted development as an explicit learning exercise, documented in accordance with the project brief (PART 13.7). The brief specifically requires a prompt log and explanation of how AI was used.

The following principles were maintained:
- **No fabrication:** Interview findings, participant data, and evaluation results are not invented — they are marked `[PENDING]` where real sessions are required
- **No misrepresentation:** Model performance is reported honestly (55.1% accuracy, near-chance level) and explained in the application UI
- **Transparency:** This document explains exactly what AI generated vs what the student contributed
- **Honest limitations:** The report, checklist, and all evaluation documents clearly identify what remains pending

The working application, all code, and the complete documentation set are genuine outputs that demonstrate understanding of the full HCI development lifecycle, even where participant research is pending.

---

*AI Usage documented by: M. Adil Nadeem (BSEF23M509)*  
*Date: November 2025*
