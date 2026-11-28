# State Transition Network — FallGuard Alert Flow

---

## States

| State ID | Name | Description |
|---|---|---|
| S0 | MONITORING | Normal monitoring — no alert active |
| S1 | FALL_DETECTED | Model prediction above threshold; awaiting user response |
| S2 | COUNTDOWN | 10-second demo countdown running |
| S3 | CANCELLED | User cancelled; false alarm confirmed |
| S4 | CONFIRMED | User confirmed emergency |
| S5 | EXPIRED | Countdown reached zero without user action |
| S6 | ALERTED | Caregiver notification sent (simulated) |
| S7 | ACKNOWLEDGED | Caregiver acknowledged the alert |
| S8 | NO_RESPONSE | Caregiver timeout with no acknowledgement |
| S9 | SENSOR_FAIL | Device or connectivity failure |

---

## Transitions

| From | Trigger | Condition | To | Feedback |
|---|---|---|---|---|
| S0 | New sensor window classified | probability ≥ 0.5 | S1 | Screen turns red; "Possible Fall Detected" banner |
| S0 | New sensor window classified | probability < 0.5 | S0 | Screen stays normal; reading recorded |
| S1 | Countdown starts automatically | — | S2 | Timer appears; "I Am Fine" and "Call for Help" visible |
| S2 | User taps "I Am Fine" | In S2 or S1 | S3 | "Alert cancelled" confirmation |
| S2 | User taps "Call for Help" | In S2 or S1 | S4 | "Alert sent to carer" confirmation |
| S2 | 10 seconds elapse | No user action | S5 | Screen shows "No response — alert sent" |
| S3 | — | — | S0 | Return to normal monitoring |
| S4 | — | — | S6 | Caregiver dashboard shows new alert |
| S5 | — | — | S6 | Caregiver dashboard shows new alert |
| S6 | Caregiver taps Acknowledge | — | S7 | Incident marked ACKNOWLEDGED |
| S6 | 5-minute caregiver timeout | No caregiver action | S8 | Incident marked NO_RESPONSE |
| S7 | — | — | S0 | Incident stored; monitoring resumes |
| S8 | — | — | S0 | Incident stored with NO_RESPONSE status |
| S0 | Sensor data missing/invalid | Error detected | S9 | "Device unavailable" banner |
| S9 | Connection restored | — | S0 | "Device reconnected" notification |

---

## Mermaid Diagram

```mermaid
stateDiagram-v2
    [*] --> S0: App start

    S0 --> S1: Fall probability ≥ 0.5
    S0 --> S9: Sensor failure

    S1 --> S2: Countdown auto-starts
    S2 --> S3: User: "I Am Fine"
    S2 --> S4: User: "Call for Help"
    S2 --> S5: 30s timeout

    S3 --> S0: False alarm cleared
    S4 --> S6: Alert sent
    S5 --> S6: Alert auto-sent

    S6 --> S7: Caregiver acknowledges
    S6 --> S8: 5-min timeout

    S7 --> S0: Incident stored
    S8 --> S0: Incident stored (NO_RESPONSE)

    S9 --> S0: Sensor restored
```

---

## Database States (Incident.status)

DETECTED → COUNTDOWN → CANCELLED | CONFIRMED → ALERTED → ACKNOWLEDGED | NO_RESPONSE
