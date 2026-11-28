# FallGuard User Manual

**Version:** 1.0  |  **Date:** 2026-11-16
**Audience:** Installation and usage guide for the academic prototype

> This is a simulation-based research prototype. It is not a certified medical or safety device.

---

## Part 1 — Installation

### Requirements

- Python 3.12 (the .venv uses Python 3.12)
- Windows 10/11 (tested), macOS, or Linux

### Step 1: Install dependencies

Open a terminal in `E:\University\HCI\project` and run:

```
.venv\Scripts\pip install -r FallGuard\requirements.txt
```

### Step 2: Train the model

The model must be trained before the backend can run.

```
cd E:\University\HCI\project\FallGuard
..\\.venv\Scripts\python fall_detection\src\train.py
```

Training takes approximately 2–10 minutes on a laptop CPU.
Training logs progress while producing a demo model artifact.

Output files created:
- `fall_detection/models/fall_detection_pipeline.joblib`
- `fall_detection/models/metadata.json`

---

## Part 2 — Starting the Application

### Start the backend (Terminal 1)

```
cd E:\University\HCI\project\FallGuard
..\\.venv\Scripts\python -m uvicorn backend.main:app --reload --port 8000
```

The API is available at: http://localhost:8000
Interactive API documentation: http://localhost:8000/docs

### Start the frontend (Terminal 2)

```
cd E:\University\HCI\project\FallGuard
..\\.venv\Scripts\streamlit run frontend\app.py
```

The interface opens at: http://localhost:8501

---

## Part 3 — Elderly Monitoring Interface

### What you see

A large status card at the top shows the current monitoring state:

| Status | Colour | Meaning |
|---|---|---|
| ✅ All Good | Blue | Normal activity detected |
| ⚠️ Possible Fall Detected | Red | Model classified movement as a fall |
| ⏳ Alert in X seconds | Amber | Countdown running — cancel if you are OK |
| 🚨 Alert Sent | Red | Carer has been notified |

### Running the simulation

1. Click **▶ Run Simulation** to send the next test-set window to the model.
2. The status card updates immediately.
3. If a fall is detected, a 10-second demo countdown begins automatically.

### Cancelling a false alarm

1. When the countdown is showing, tap **✅ I Am Fine**.
2. The alert is cancelled and the system returns to normal.
3. The incident is stored as a false alarm (is_false_alarm = true).

### Confirming an emergency

1. If you have fallen and need help, tap **🚨 Call for Help**.
2. The system sends a simulated alert to your carer immediately.
3. The carer dashboard shows the alert with your status.

### What happens if you do nothing

If the countdown reaches zero without any action, the system automatically sends
a simulated alert to your carer (representing the case where the user is incapacitated).

---

## Part 4 — Caregiver Dashboard

### Overview panel

The top row shows four metrics:
- **Active Alerts** — alerts waiting for your response
- **Total Incidents** — all incidents ever recorded
- **Acknowledged** — incidents you have responded to
- **False Alarms** — incidents cancelled by the user

### Responding to an active alert

1. Active alerts appear as cards in the **Active Alerts** section.
2. Each card shows: incident ID, status, predicted class, confidence, detection time, battery.
3. Optionally type a note in the text field.
4. Click **✅ Acknowledge** to confirm you have received the alert.

### Viewing incident history

The **Incident History** section lists the 20 most recent incidents.
Expand any row to see full details including:
- Predicted class and confidence
- Demo classification and whether an alert was created
- Alert status and timestamps
- Whether it was a false alarm
- Caregiver note (if added)

### Status icons

| Icon | Status | Meaning |
|---|---|---|
| 🔵 | DETECTED | Fall just detected |
| 🟡 | COUNTDOWN | Countdown running |
| ⚪ | CANCELLED | User cancelled (false alarm) |
| 🟠 | CONFIRMED | User confirmed emergency |
| 🔴 | ALERTED | Alert sent to carer |
| 🟢 | ACKNOWLEDGED | Carer responded |
| ⛔ | NO_RESPONSE | Carer did not respond within 5 minutes |

---

## Part 5 — Troubleshooting

| Problem | Solution |
|---|---|
| "Backend offline" banner | Start uvicorn in Terminal 1 |
| "Model not found" error | Run `train.py` first |
| Countdown does not start | Click Run Simulation; fall must be detected |
| Incidents not showing | Refresh dashboard (click Refresh button) |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |

---

## Part 6 — Limitations

- This is a simulation. Notifications go nowhere — there is no SMS, push, or phone call.
- The dataset does not contain participant IDs; subject-independence cannot be guaranteed.
- Battery percentage is randomly simulated at detection time.
- The model uses pre-segmented windows; it does not process continuous raw sensor streams.

## Intended device interaction

The watch concept has two screens: a normal time display and a possible-fall alert. The watch vibrates at alert onset and displays a 10-second demo countdown. A single physical side-button press during the countdown cancels the alert and returns the wearer to the clock. If the timer expires, the proposed mobile experience sends a phone notification that opens the active incident. The concept places acknowledgement before device status and recent incidents. For the browser demo, check the Caregiver Dashboard directly. The browser shows a simulated in-app alert. Use the local browser application for the running demonstration.
