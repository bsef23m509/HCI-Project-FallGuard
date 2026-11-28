# FallGuard — Design inspection and accessibility protocol

Use this repeatable inspection before and after interface changes. The heuristic report records the observed design findings. The participant evaluation plan covers think-aloud sessions and SUS.

| Check | Intended watch and phone | Desktop simulation |
|---|---|---|
| Visibility and feedback | Inspect clock, timer, cancellation cue, notification text and acknowledgement. | Inspect status banner, countdown, cancellation return, active alert and saved note. |
| Error prevention | Walk through the cancellation and expiry alternatives from the same watch state. | Inspect the two-step emergency confirmation, repeated replay and service errors. |
| Readability | Check timer in glare and on small screens. Review icon and colour with text, and assess cancellation by touch. | Check contrast, magnification, focus order, keyboard access and screen-reader announcements. |
| Touch and hardware | Inspect touch action size on the phone. Measure button reach and force on a later physical watch. | Inspect the primary button targets at relevant viewport sizes and zoom. |
| Recovery | Consider a missed or disabled notification and how the active incident can still be found. | Try invalid replay, offline service, failed actions and retry. |

Use WCAG 2.2 as web guidance. The interface uses a 48 CSS px design target for important actions where possible. WCAG 2.5.8 defines an AA minimum of 24 by 24 CSS px with exceptions. Neither selected contrast checks nor this inspection establish full conformance. Record each issue, the interface and state, the observed impact, the proposed fix and the re-test.

## Repeatable software checks

Use Colour Contrast Analyser on the watch countdown and phone status text. Use Lighthouse on the local caregiver dashboard at desktop and narrow browser widths. Record the screen state with each result and follow up manually on keyboard focus and dynamic feedback. See the [usability testing tools protocol](../09_Evaluation/Usability_Testing_Tools.md).
