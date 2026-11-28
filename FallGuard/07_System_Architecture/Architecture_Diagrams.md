# FallGuard — Architecture diagrams

## Desktop simulation

```
SisFall-derived inputs
        ↓
Replay adapter → Logistic Regression demo trigger
        ↓
     FastAPI ↔ SQLite incident records
        ↕
Streamlit monitoring, caregiver dashboard, history, simulator and About
```

Streamlit requests state and submits user actions. FastAPI checks countdown expiry on a status poll and records incident outcomes. SQLite stores a single local demonstration workspace.

## Intended watch and phone

```
Motion sensor → possible-fall detection → watch cue and countdown
                                              ↓           ↓
                                    side button cancels  expiry escalates
                                              ↓           ↓
                                         return to clock  incident + phone push
                                                              ↓
                                                  caregiver opens the incident
                                                              ↓
                                                      acknowledge and record
```

The Figma storyboard depicts the watch and phone states. Hardware sensing, an independent timer, authenticated mobile delivery, and incident routing are future implementation.

## Event handling

| Event | Desktop component | Intended device component |
|---|---|---|
| Start incident | Replay route and model inference | Sensor and detection pipeline |
| See countdown | Monitoring page with status polling | Watch display and vibration |
| Cancel | Browser action writes CANCELLED to SQLite | Side-button event suppresses the notification |
| Expire | Next status poll exposes ALERTED | Independent escalation service sends phone push |
| Acknowledge | Caregiver page records receipt and notes | Phone view records receipt against the incident |
