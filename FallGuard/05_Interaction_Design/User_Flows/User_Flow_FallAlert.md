# FallGuard — User flows

The flows are derived from Margaret’s and David’s to-be task analyses. The watch and phone are design concepts. Streamlit implements the desktop simulation.

## Intended watch and phone

1. **UF-W1 · Normal:** the wearer sees the watch clock.
2. **UF-W2 · Possible fall:** the watch vibrates and presents a readable countdown and side-button instruction.
3. **UF-W3 · Cancel:** if the wearer is okay, one press ends the countdown, returns to the clock and suppresses the phone notification.
4. **UF-W4 · Escalate:** if the countdown expires, send an incident-specific phone notification. If notifications are disabled, keep the incident visible in the caregiver app when opened.
5. **UF-W5 · Respond:** the caregiver taps the notification, reads the incident time and status, acknowledges it, and can add a note or review history. Acknowledgement records receipt.

## Desktop simulation

1. **UF-D1 · Replay:** open Device Simulator and step through the curated sequence. A possible-fall output creates an incident and opens My Monitoring. Ordinary input keeps the demo in normal operation.
2. **UF-D2 · Countdown:** read the banner and time remaining. Select I’m OK to return to monitoring, select Get Help Now and confirm to activate the alert, or wait for the next status poll after expiry.
3. **UF-D3 · Caregiver:** open the dashboard, find the active alert, enter an optional note, and select Acknowledge. Review the stored outcome in Incident History by status or cancellation flag.
4. **UF-D4 · Recover:** a replay during an active countdown is rejected. Invalid replay input produces validation feedback. When the backend is unavailable, the caregiver page shows a service message. Retry after the service is available.

The state-transition network provides the conditions, user feedback and evidence for each branch.
