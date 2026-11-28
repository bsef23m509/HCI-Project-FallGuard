# FallGuard — Interaction design system

**Edition:** 28 November 2026

| Element | Desktop simulation | Intended watch and phone |
|---|---|---|
| Normal state | Green with text and icon; visible monitoring status | Readable watch clock; caregiver can open current device status |
| Possible fall | Amber banner with a live countdown | High-contrast timer plus vibration and an instruction pointing to the raised side button |
| Active alert | Red or alert styling paired with readable status and action | Concise notification and a prominent incident card |
| Feedback | Cancellation returns to normal; acknowledgement is stored with the note | Watch returns to clock; mobile acknowledgement is visible in the incident and history |
| Layout | Wider browser rows for summary metrics and history | Prioritise timer and one physical control on the watch; put the main incident action first on the phone |
| Scope | Streamlit components and custom status banners | SVG storyboard, with a generic lock-screen notification specification |

Use legible type and language, consistent action names, and text or icons alongside colour. Aim for 48 CSS px for primary on-screen actions where practical. Use WCAG 2.2 to guide contrast, focus, reflow and pointer-target inspection. The design target is distinct from WCAG’s minimum. Assess the physical button separately through reach, force and cue recognition on hardware.

See the annotated wireframes and prototype specification for examples. Colours and type in the SVG artwork support a visual concept rather than a claim of implementation-wide accessibility conformance.
