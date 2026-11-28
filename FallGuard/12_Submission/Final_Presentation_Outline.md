# FallGuard — Final Presentation Outline
## ~14 Slides · ~10–15 Minutes

> **Note:** This is the content outline for `Final_Presentation.pptx`.
> A PPTX file requires Microsoft PowerPoint or a compatible tool to generate.
> The slide content below is fully ready to paste into any presentation tool.

---

## 14-slide presentation

1. **FallGuard** — wearable alert simulation and caregiver dashboard.
2. **The problem** — timely cancellation for the wearer and meaningful alert feedback for the caregiver.
3. **Persona variations** — compare wearer dexterity, vision and device familiarity, and responder proximity, availability and responsibility. Use Margaret and David as the detailed scenarios.
4. **Design method** — Benyon’s PACT, Dix et al.’s evaluation distinctions, task analysis and artefacts.
5. **Empathy maps and personas** — translate scenario assumptions into design decisions.
6. **As-is and to-be journeys** — compare manual check-ins with the staged alert path.
7. **Requirements** — replay, cancellation, escalation, acknowledgement, history and accessibility targets.
8. **Alert state transitions** — show browser confirmation, expiry and acknowledgement.
9. **System architecture** — SisFall-derived demo inputs, Logistic Regression trigger, FastAPI, SQLite and Streamlit.
10. **From watch to caregiver** — show the countdown and cancellation choice, then the proposed phone notification that opens the active incident on expiry, followed by acknowledgement.
11. **Working prototype** — demonstrate replay, countdown, cancellation, caregiver response and history.
12. **Design inspection** — discuss visibility, error prevention and accessibility. Keep formative participant testing distinct.
13. **Limitations and next study** — live phone delivery and clickable Figma wiring are pending. Plan checks for closed-view delivery, cancellation suppression, and opening the right incident.
14. **What was delivered** — summarise the HCI workflow, supporting artefacts and local demo.

The 11 existing API tests passed. The browser workflow was also checked with Streamlit AppTest and an isolated SQLite database. The study instruments are prepared for future participant evaluation.
