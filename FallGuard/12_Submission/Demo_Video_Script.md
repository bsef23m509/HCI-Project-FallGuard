# FallGuard — Demo Video Script and Storyboard

**Document:** DEMO-SCRIPT-v1.0  
**Project:** FallGuard — Wearable-Based Fall Detection  
**Target duration:** 3–5 minutes  
**Recording tool:** Screen recording software (OBS Studio, Loom, or similar)  
**Audio:** Voiceover or on-screen captions

---

## Pre-Recording Checklist

- [ ] Backend running: `cd E:\University\HCI\project\FallGuard && ..\.venv\Scripts\python -m uvicorn backend.main:app --port 8000`
- [ ] Frontend running: `..\.venv\Scripts\streamlit run frontend\app.py --server.port 8501`
- [ ] Browser open at `http://localhost:8501`
- [ ] Screen recording started
- [ ] Microphone tested (if voiceover)
- [ ] Database cleared of old incidents (delete `backend/fallguard.db` and restart backend)
- [ ] Browser zoom at 100%

---

## Scene 1 — Introduction (0:00–0:20)

**Duration:** 20 seconds  
**Screen:** Title card or FallGuard home page loading

**Narration script:**
> "This is FallGuard — an undergraduate HCI project demonstrating wearable-based fall detection with a caregiver notification dashboard. The system uses a Logistic Regression model trained on the SisFall Enhanced dataset to classify motion windows as falls or non-falls. It is a simulation-based research prototype, not a certified medical device."

**Actions:**
- Show the FallGuard logo or the app loading screen.
- Let the My Monitoring page fully render (green "All is well" banner visible).

**Notes for recording:** Keep cursor still while narrating. Ensure green banner is fully visible.

---

## Scene 2 — Elderly Monitoring Interface (Normal State) (0:20–0:50)

**Duration:** 30 seconds  
**Screen:** My Monitoring page (normal state)

**Narration script:**
> "This is the My Monitoring interface designed for elderly users. The design prioritises very large text, high contrast, and plain language — following WCAG 2.2 accessibility guidelines. The green banner immediately communicates that all is well. Below it, three metric cards show that monitoring is active, the simulated device has 85% battery, and no reading has been taken yet."

**Actions:**
1. Point cursor slowly to the green "All is well" banner.
2. Move cursor to each of the three metric cards (Monitoring, Battery, Last reading).
3. Point to the sidebar showing the navigation pages.

**Notes for recording:** Speak slowly — this is the main interface elderly users will interact with. Demonstrate sidebar navigation briefly.

---

## Scene 3 — Device Simulator (Auto-run Demo) (0:50–1:30)

**Duration:** 40 seconds  
**Screen:** Device Simulator page

**Narration script:**
> "To demonstrate fall detection, I'll open the Device Simulator. This replays real SisFall test recordings from a held-out test set — no data is generated randomly. Each step sends one 512-sample sensor window to the backend, which extracts 16 statistical features and runs the Logistic Regression classifier. I'll press Auto-run, which advances through the 30-window demo sequence every 0.5 seconds."

**Actions:**
1. Click "Device Simulator" in the sidebar.
2. Wait for the page to load showing "Step 0 / 30".
3. Click the "▶ Auto-run" button.
4. Watch as steps advance: green "Non Fall" results appear for the first several windows.
5. Narrate as you watch: *"Each step runs the ML pipeline on a real sensor recording. The fall probability stays low for normal movement windows..."*

**Notes for recording:** Auto-run fires every 0.5s. The demo is designed so falls appear after several non-fall windows. Be ready to narrate as the fall detection triggers.

---

## Scene 4 — Fall Detection and Auto-Navigation (1:30–2:00)

**Duration:** 30 seconds  
**Screen:** Auto-transition to My Monitoring

**Narration script:**
> "Here — a fall has been predicted. The app immediately switches to the My Monitoring page, where the amber alert banner appears with a 10-second countdown. The system gives the elderly user 10 seconds to cancel the alert if it was a false alarm, before automatically notifying the caregiver."

**Actions:**
1. Watch the app automatically switch to My Monitoring.
2. The amber "⚠ Unusual movement detected" banner appears with the countdown.
3. Point to the countdown progress bar: *"The countdown is visible, counting down from 10 seconds."*
4. Point to the "I'm OK" and "Get Help Now" buttons.

**Notes for recording:** The transition is automatic — do not click anything. Let the viewer see the transition happen on its own. This demonstrates the HCI design decision to auto-redirect on fall detection.

---

## Scene 5 — Cancel a False Alarm (2:00–2:30)

**Duration:** 30 seconds  
**Screen:** My Monitoring — Countdown → Normal

**Narration script:**
> "If this was a false alarm — for example, the user sat down quickly — they can press 'I'm OK' to cancel the alert. The system returns immediately to the Normal state. No caregiver notification is sent. This addresses a key pain point identified in user research: elderly users fear bothering family members unnecessarily."

**Actions:**
1. Click the "✓ I'm OK — Cancel Alert" button.
2. The status returns to green "All is well".
3. Point to the green banner.

**Notes for recording:** Click the button decisively. Show the full green banner after cancellation. Pause briefly to let the viewer register the state change.

---

## Scene 6 — Let Countdown Expire and Escalate to Alert (2:30–3:00)

**Duration:** 30 seconds  
**Screen:** Device Simulator → My Monitoring → Alert Sent

**Narration script:**
> "Now let me show what happens when the user does not respond. I'll run the simulator again until a fall is detected, and this time I'll let the countdown expire. The system automatically escalates to ALERTED after 10 seconds, simulating the scenario where the user may be unconscious or unable to reach their device."

**Actions:**
1. Navigate back to Device Simulator.
2. Click Auto-run again.
3. Wait for another fall detection and auto-navigation.
4. On the monitoring page, do NOT click any buttons.
5. Watch the countdown reach zero — the banner turns red: "🚨 Alert sent to your carer".

**Notes for recording:** Let the full 10 seconds elapse on screen. This demonstrates the auto-escalation behaviour. Keep narration calm to avoid alarming tone.

---

## Scene 7 — Caregiver Dashboard and Acknowledgement (3:00–3:30)

**Duration:** 30 seconds  
**Screen:** Caregiver Dashboard

**Narration script:**
> "On the Caregiver Dashboard, David — our caregiver persona — sees the active alert. The card shows the timestamp, fall probability, and device battery. David can add a short note describing what action he took, then click Acknowledge. The note is saved and immediately echoed back as confirmation."

**Actions:**
1. Click "Caregiver" in the sidebar.
2. Show the active alert card with red border.
3. Type a note in the text field: "Called Margaret — she is fine, tripped on a rug."
4. Click "✓ Acknowledge Alert".
5. Show the green success message: "Incident #N acknowledged. Note saved: 'Called Margaret — she is fine, tripped on a rug.'"

**Notes for recording:** Type the note slowly so it is readable on screen. Pause after clicking Acknowledge to show the success message.

---

## Scene 8 — Incident History (3:30–4:00)

**Duration:** 30 seconds  
**Screen:** Incident History page

**Narration script:**
> "The Incident History page shows all incidents from the current session. David can filter by status or false alarm type, and see the caregiver note attached to each acknowledged incident. This addresses another key caregiver need: a persistent record for discussions with a GP or social care provider."

**Actions:**
1. Click "Incident History" in the sidebar.
2. Show the table with two or more incidents.
3. Point to the "Carer note" column showing the saved note.
4. Open the Filter expander briefly to show the filter controls.

**Notes for recording:** Scroll the table if needed to show the carer note column.

---

## Scene 9 — About Page / Model Transparency (4:00–4:20)

**Duration:** 20 seconds  
**Screen:** About page

**Narration script:**
> "The About page is an important part of the HCI design — it maintains academic and ethical transparency. The model achieves 55.1% test accuracy and 0.531 ROC-AUC on the SisFall Enhanced dataset — near chance level. This is prominently disclosed. FallGuard is a research prototype demonstrating HCI methodology, not a production medical device."

**Actions:**
1. Click "About" in the sidebar.
2. Point to the red disclaimer banner.
3. Point to the three metric cards: Accuracy, ROC-AUC, Fall Recall.

---

## Scene 10 — Closing Statement (4:20–4:30)

**Duration:** 10 seconds  
**Screen:** Return to My Monitoring — Normal State

**Narration script:**
> "FallGuard demonstrates a full HCI-to-implementation pipeline: from user research with elderly users and caregivers, through empathy maps, personas, journey maps, wireframes, and usability evaluation, to a working end-to-end prototype. Thank you."

**Actions:**
1. Navigate back to My Monitoring.
2. Show the green "All is well" banner.
3. Fade out or stop recording.

---

## Post-Recording Notes

- Trim any dead time between scenes in a video editor (iMovie, DaVinci Resolve, Clipchamp).
- Add captions for accessibility (auto-generate in Clipchamp/YouTube, then correct).
- Target resolution: 1920×1080 at 30fps.
- Export as MP4, H.264 codec.
- File name: `FallGuard_Demo_v1.mp4`
- Maximum file size for submission: check submission guidelines.
