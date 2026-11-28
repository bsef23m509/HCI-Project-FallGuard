# FallGuard on the watch and phone

These concept frames show the intended devices. The local Streamlit app demonstrates the same alert lifecycle in a browser. Each SVG uses editable text and vector shapes.

| Device and state | Concept frame | Interaction |
|---|---|---|
| Watch, normal | [Normal time](Watch_Normal.svg) | Show the time and date. A staged possible-fall event opens the alert state. |
| Watch, alert | [Possible fall](Watch_Alert.svg) | Vibrate on entry and show the 10-second demo countdown. Press the single physical side button to cancel and return to the clock. |
| Phone, active alert | [Active caregiver alert](Caregiver_Active_Alert.svg) | After escalation, a proposed phone notification opens this alert. The screen shows the event time and presents acknowledgement as the primary action. |
| Phone, acknowledged | [Acknowledged alert](Caregiver_Acknowledged.svg) | Confirm that the caregiver received the alert. Update the history label and preserve watch status below it. |

## Wearer control

The large time display is the main element in the normal state. In the alert, a high-contrast countdown and plain-language message explain what is happening. Vibration helps the wearer notice the change. A persistent “I’m OK” instruction points to the raised side button, which can be located by touch and pressed once. Returning to the clock confirms cancellation.

The watch drawing shows the initial value used in the ten-second desktop demonstration. Evaluate real button reach, force, legibility in glare, and response time with wearers who have varying hand mobility and vision before setting a hardware default.

[Storyboard on the existing Figma canvas](https://www.figma.com/design/lB5Bhsu7uRiuXY0BfwVERg/FallGuard-HCI-Prototype?node-id=17-2) · [Local source artwork](FallGuard_Watch_and_Phone.svg). The Figma import contains the four visual states. The browser demo illustrates the timed interaction.

## Caregiver priorities

The phone places the active alert before watch status and history. The 50-pixel acknowledgement control has one clear purpose. Acknowledgement means the caregiver marked the alert as received. A previous incident stays visible in the history section.

## Mobile notification entry point

The caregiver can be away from their desk with the caregiver view closed. When a watch alert escalates, the proposed phone notification reads **“FallGuard · Possible fall”** with the message **“Open FallGuard to review the alert.”** Tapping it opens the relevant incident. A cancellation during the countdown stops escalation. If phone notifications are unavailable, the active alert remains visible when the caregiver opens the dashboard.

The existing Figma storyboard contains the active and acknowledged phone screens. The notification entry point is specified here. Figma transitions and real phone delivery are pending.

## Relationship to the desktop simulation

The Streamlit monitoring screen includes a two-step emergency confirmation for demonstration. The proposed watch uses automatic escalation and one physical cancellation control. The desktop can allocate more space to incident details. Review terminology, ordering, action outcomes and simulation claims across designs. Exact visual parity adds little when the intended devices and interaction methods differ.

The watch vibration, physical side-button behaviour and phone notification describe the intended device design. The browser demonstration uses replay, visible status and an in-app caregiver alert.
