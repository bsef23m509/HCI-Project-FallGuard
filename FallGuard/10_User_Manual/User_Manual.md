# FallGuard — User manual

**Edition:** 28 November 2026

FallGuard demonstrates a staged wearer-to-caregiver flow. The watch and phone storyboard explains the intended devices. The running system is a local browser simulation.

## Start the local simulation

1. Open the project workspace in a terminal. Use the Python environment and dependencies described in the project README. The demo uses the supplied model file and local SisFall-derived replay inputs.
2. From the FallGuard directory, start FastAPI in the first terminal.
3. Start Streamlit from the same directory in a second terminal.

```powershell
..\.venv\Scripts\python.exe -m uvicorn backend.main:app --port 8000
..\.venv\Scripts\python.exe -m streamlit run frontend/app.py
```

Open http://localhost:8501. Keep both terminals running. The FastAPI documentation is at http://localhost:8000/docs.

## Run the desktop demonstration

| Step | What to do | What you should see |
|---|---|---|
| Replay | Open Device Simulator and step through the curated sequence until it stages an alert. | The app opens My Monitoring and shows a possible fall with time remaining. |
| Cancel | Select I’m OK within the 10-second demo countdown. | Monitoring returns to normal and history records Cancelled. |
| Escalate | Trigger another staged alert and let the timer expire. Keep a status view open so the app polls the backend. | The active alert appears in the caregiver dashboard. |
| Confirm directly | During a separate active countdown select Get Help Now and confirm. | The desktop demo activates the same simulated alert. |
| Acknowledge | Open Caregiver Dashboard, review the incident, add an optional note and select Acknowledge. | The outcome and note are saved. |
| Review history | Open Incident History and filter by status or cancellation flag. | The previous cancelled and acknowledged outcomes remain visible. |

The device battery is simulated. Any model confidence displayed by the desktop interface is a demo output and carries no estimated real-world likelihood. Acknowledgement records receipt.

## Intended watch and mobile use

The watch shows a clock during normal activity. A possible fall would trigger a vibration and a readable countdown. A single side-button press cancels a false alarm and returns the clock. If the interval expires, the intended phone notification opens the relevant active incident. The caregiver can acknowledge the incident and review its history. If the notification is disabled, the incident remains available in the proposed caregiver view.

Use the linked Figma storyboard in the design specification to discuss these states. The design is static. The phone delivery and physical watch controls require a later device build.

## Troubleshooting

| Symptom | Action |
|---|---|
| Service unavailable | Start FastAPI on port 8000, then refresh the Streamlit tab. |
| Simulator reports missing data or a model file | Confirm the local SisFall archive and joblib file at the locations described in the README. |
| Replay already active | Cancel the current countdown or allow the status view to process expiry before replaying again. |
| Active alert blocks the next walkthrough | Open Caregiver Dashboard and acknowledge the staged incident first. |

The simulation is for the course demonstration. Use the separate test record and usability study plan for evidence and further evaluation.
