# FallGuard

**A wearable fall-alert concept and a working caregiver dashboard simulation.**

FallGuard is an undergraduate human–computer interaction project about what happens after a possible fall. An older adult living at home gets a short window to cancel a false alarm. If the alert escalates, a family caregiver can open the incident, acknowledge it and find it again in history. A local desktop demo exercises that handoff, and a Figma storyboard shows how it could work across a watch and phone.

[Run the demo](#run-locally) · [Open the Figma storyboard](https://www.figma.com/design/lB5Bhsu7uRiuXY0BfwVERg/FallGuard-HCI-Prototype?node-id=17-2) · [Read the final report](FallGuard/11_Final_Report/Final_Report.md) · [View the presentation](FallGuard/12_Submission/FallGuard_Presentation_Minimal.pptx)

![Four FallGuard concept screens showing the watch clock, watch fall countdown, active caregiver phone alert and acknowledged incident](FallGuard/06_Prototypes/High_Fidelity/Wearable_and_Mobile/FallGuard_Watch_and_Phone.svg)

## One alert, two experiences

| Step | Intended watch and phone | Working desktop simulation |
| --- | --- | --- |
| Monitor | The watch shows the time during normal activity. | **My Monitoring** shows the current state. The **Caregiver Dashboard** shows device status and a simulated battery level. |
| Detect a possible fall | The watch vibrates and displays a large countdown and a short cancellation instruction. | **Device Simulator** replays a curated sequence of SisFall-derived inputs and opens **My Monitoring** when an alert starts. |
| Cancel a false alarm | The wearer presses one physical side button and returns to the clock. Cancellation suppresses the proposed phone notification. | **I’m OK** cancels during the 10-second demo window and saves a cancelled incident. |
| Escalate and respond | A phone notification opens the specific incident. The caregiver can acknowledge it and review its history. | On expiry, the caregiver sees the active incident in the dashboard, can add a note and acknowledge it. **Incident History** keeps both cancelled and acknowledged outcomes. |

The watch and phone are a static design storyboard. The running demo uses browser alerts and local data. Physical sensing, vibration, live push, and clickable Figma transitions belong to later phases. The Logistic Regression artifact stages demo events, and its fall-detection performance is unvalidated.

## Run locally

The setup below starts at the **repository root**, which contains `FallGuard/`. Use Python 3.12, the version used for the project’s local verification.

### 1. Install dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r FallGuard/requirements.txt
```

On macOS or Linux, use `python3` to create the environment and `./.venv/bin/python` in place of `.\.venv\Scripts\python.exe` below. From inside `FallGuard/`, the corresponding path is `../.venv/bin/python`.

### 2. Prepare the replay data and model

Download the [SisFall Enhanced dataset](https://www.kaggle.com/datasets/nvnikhil0001/sisfall-enhanced) and place its `Three Classes` folder under `SisFall-Enhanced/` next to `FallGuard/`. Keep the original filenames.

```text
<repository root>/
├── FallGuard/
│   └── fall_detection/
│       └── models/
│           └── fall_detection_pipeline.joblib
└── SisFall-Enhanced/
    └── Three Classes/
        ├── x_train_3, y_train_3
        ├── x_val_3,   y_val_3
        ├── x_test_3,  y_test_3
        └── weights_3.txt
```

The dataset and generated model are excluded from Git. Build the demo artifact once from the repository root. If the file is already present, you can skip this step.

```powershell
.\.venv\Scripts\python.exe FallGuard/fall_detection/src/train.py
```

The training script reads all three splits and extracts features before saving the demo artifact. Allow several minutes for this first run. Runtime replay reads `x_test_3` and `y_test_3`. The [training notes](FallGuard/fall_detection/README.md) explain the legacy label mismatch, and the [dataset inspection](FallGuard/docs/dataset_inspection.md) records the verified file layout. The original dataset is described in the [SisFall paper](https://doi.org/10.3390/s17010198).

### 3. Start the demo

Use two terminals and keep both running.

**Terminal 1 · FastAPI**

```powershell
cd FallGuard
..\.venv\Scripts\python.exe -m uvicorn backend.main:app --port 8000
```

**Terminal 2 · Streamlit**

```powershell
cd FallGuard
..\.venv\Scripts\python.exe -m streamlit run frontend/app.py
```

Open [the dashboard](http://localhost:8501) or [the API reference](http://localhost:8000/docs).

### Try both alert paths

1. **Cancel.** In **Device Simulator**, select **Step** until an alert starts. In **My Monitoring**, select **I’m OK** before the countdown expires.
2. **Escalate.** Replay another possible fall and keep **My Monitoring** open until the timer expires. In **Caregiver Dashboard**, review the active incident, add an optional note and select **Acknowledge**.
3. **Verify.** Open **Incident History** and confirm you can find both outcomes. During a separate countdown, **Get Help Now** also demonstrates a two-step confirmation that escalates the simulated alert.

The [user manual](FallGuard/10_User_Manual/User_Manual.md) has a fuller walkthrough and troubleshooting steps.

## How it works

```mermaid
flowchart LR
    DATA["SisFall-derived inputs"] --> SIM["Streamlit device simulator"]
    SIM --> API["FastAPI"]
    API --> MODEL["Logistic Regression demo trigger"]
    MODEL --> STATE["Alert state and cancellation window"]
    STATE --> DB[("SQLite incidents and notes")]
    STATE --> UI["Monitoring, caregiver and history views"]
    DB --> UI
```

Streamlit presents the flow. FastAPI handles predictions and incident transitions, and SQLite keeps the outcomes and caregiver notes across runs. In the desktop version, a status poll processes countdown expiry. See the [architecture notes](FallGuard/07_System_Architecture/Architecture_Document.md) and [state transition network](FallGuard/05_Interaction_Design/STNs/STN_Alert_Flow.md).

## HCI process and evidence

The design uses Benyon’s **PACT** framework to consider people, activities, contexts and technologies. Scenario-based personas explore variation in wearer dexterity, vision and phone familiarity, as well as caregiver proximity and availability. The project traces those scenarios through empathy maps, journeys, task analysis, requirements, flows, wireframes and the device storyboard. The traceability workbook connects 15 use cases to design decisions and checks. Nielsen’s heuristics informed the design inspection, while Git and Jira tracked implementation milestones.

- **Functional verification.** Eleven API tests passed. Fourteen of fifteen targeted desktop checks matched expectations. The remaining case showed that the API could accept a cancellation after expiry if it arrived before the next status poll. [Test results and planned regression checks](FallGuard/09_Evaluation/Test_Results.md)
- **Usability evaluation plan.** Future sessions cover watch alert comprehension and cancellation, mobile incident acknowledgement, and desktop history. The plan captures task success, time, errors, SUS and interview feedback. [Participant evaluation plan](FallGuard/09_Evaluation/Evaluation_Plan.md)
- **Usability testing tools.** Colour Contrast Analyser is planned for the watch and phone artwork, Lighthouse for the browser dashboard, and UXtweak for task testing once the Figma flows are clickable. [Tool setup and evidence guide](FallGuard/09_Evaluation/Usability_Testing_Tools.md)

To rerun the API suite, start the app once so it creates its SQLite database. Then run this from `FallGuard/` with the replay inputs and model in place. The integration tests use the local demo database and may create test incidents.

```powershell
..\.venv\Scripts\python.exe -m pytest backend/tests/test_api.py -q
```

## Explore the project

| Area | Where to start |
| --- | --- |
| Interaction rationale | [Problem statement](FallGuard/02_HCI_Analysis/Problem_Statement.md), [design rationale and appendices](FallGuard/11_Final_Report/Design_Rationale.md) |
| Requirements and coverage | [Requirements and priorities](FallGuard/04_Requirements_and_To_Be_Design/Requirements_Document.md), [traceability workbook](FallGuard/08_Implementation/Traceability_Matrix.xlsx) |
| Interface design | [Wireframes](FallGuard/06_Wireframes/Wireframes_FallGuard.md), [design system](FallGuard/06_Prototypes/Design_System/Design_System.md), [watch and phone specification](FallGuard/06_Prototypes/High_Fidelity/Wearable_and_Mobile/Wearable_and_Mobile_Concepts.md) |
| Source code | [Streamlit frontend](FallGuard/frontend), [FastAPI backend](FallGuard/backend), [replay and inference code](FallGuard/fall_detection) |
| Project handoff | [Final report PDF](FallGuard/11_Final_Report/Final_Report.pdf), [submission inventory](FallGuard/12_Submission/Submission_Checklist.md), [AI usage](FallGuard/12_Submission/AI_Usage_and_Prompts.md), [initial master prompt](initial_master_prompt.txt) |
