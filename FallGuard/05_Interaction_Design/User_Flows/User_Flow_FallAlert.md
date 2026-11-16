# User Flow — Fall Alert Detection and Response

---

## Flow: Potential Fall Detected → Alert Resolved

```
[Sensor window arrives]
        |
        v
[Model predicts probability]
        |
   +---------+
   | p < 0.5 |---YES---> [Normal reading] ---> [Update monitoring screen] ---> END
   +---------+
        |
       NO
        |
        v
[Status: FALL_DETECTED]
[UI: Red banner "Possible Fall Detected"]
[Countdown starts: 30 seconds]
        |
        v
[User sees alert screen]
        |
   +----+----+
   |         |
   v         v
["I Am Fine"] ["Call for Help"]     [No action — countdown]
   |               |                       |
   v               v                       v
[Cancel alert] [Confirm emergency]    [30s expires]
[Status: CANCELLED] [Status: CONFIRMED] [Status: EXPIRED]
[false alarm flag]       |                  |
   |                     +--------+---------+
   v                              v
[Return to             [Status: ALERTED]
 NORMAL screen]        [Caregiver notified - simulated]
                       [Caregiver dashboard shows alert card]
                                  |
                             +----+----+
                             |         |
                             v         v
                      [Caregiver     [5-min timeout]
                       Acknowledges]      |
                             |            v
                      [Status:       [Status:
                     ACKNOWLEDGED]  NO_RESPONSE]
                             |            |
                             +----+--------+
                                  v
                         [Incident stored]
                         [Return to monitoring]
```

---

## Error Paths

| Error | Trigger | Response |
|---|---|---|
| Sensor unavailable | No data received | "Device unavailable" banner |
| Backend offline | API timeout | "Cannot connect to service" message |
| Invalid window | NaN/Inf in sensor data | Prediction skipped; logged |
| Duplicate alert | Alert already active | Suppress second alert; log warning |
