# FallGuard — Problem statement

A possible fall creates two different problems. The wearer needs a clear chance to correct a mistaken alert while distracted or unable to reach a phone. The family caregiver needs to notice an escalation away from the dashboard, identify the incident and record that it was seen. The design should support independence and avoid treating an uncertain event as a confirmed fall.

## Design contexts

| Context | Main workflow |
|---|---|
| Intended watch and phone | The watch draws attention with vibration and a readable countdown. One physical side-button press cancels the alert if the wearer is okay. On escalation, the phone notification opens the related incident, where the caregiver can acknowledge it and see the updated history. |
| Desktop simulation | A curated SisFall-derived replay stages incidents in Streamlit. The wearer cancels or confirms in My Monitoring, or allows the simulated countdown to expire. The caregiver opens the dashboard and acknowledges the in-app alert. SQLite preserves the outcome. |

## Scope

The core project scenario is an older adult at home and a family caregiver checking from elsewhere. At-home recovery can reuse the flow, subject to separate research. Care homes, hospital wards, and multiple residents require role, privacy, routing and operational validation beyond this prototype.

The current personas and empathy maps are scenario-based design work. The research plan describes how to gather participant evidence. Technical model accuracy, alert-delivery latency and physical watch behaviour require separate measurements.

## How to assess the design

Use staged tasks to check whether a wearer can notice the alert, find the cancellation action and recognise the outcome. Check whether a caregiver can identify and acknowledge the correct incident, see the previous outcome in history and understand why a notification appeared. Use timing, errors and assistance in participant sessions, and assess model or delivery performance separately.
