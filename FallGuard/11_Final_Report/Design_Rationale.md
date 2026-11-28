# FallGuard — Design rationale

**Edition:** 28 November 2026

## From design assumptions to an interface

The sequence is empathy maps → personas → as-is journeys → as-is HTAs → requirements and improved task models → user flows → state transitions → wireframes → high-fidelity storyboard and implementation → evaluation. The current as-is artefacts illustrate a plausible household. The discovery study will revisit the sequence using observations and interviews.

| Decision | Design reason | Desktop and intended device |
|---|---|---|
| Give cancellation a single obvious action | Margaret’s hand stiffness makes precise gestures harder under interruption. | Desktop I’m OK and intended raised watch side button. Both return to a readable default view. |
| Make escalation visible away from the caregiver view | David may be between meetings or off the dashboard. | Desktop in-app alert. Intended mobile push opens the matching incident, with a minimal lock-screen message. |
| Make acknowledgement distinct from intervention | A caregiver needs to record receipt and understand what happened later. | Same outcome in desktop history and acknowledged phone concept. The caregiver may contact the wearer separately. |
| Put the critical action before context | The wearer has little reading time and the caregiver may be interrupted. | Timer and cancellation first on the watch. Incident and acknowledgement first on the phone. |
| Use visible status and error recovery | It should be clear whether a press worked and what to do after failure. | Text, icons and colour in the desktop; tactile and visual cues on the watch. The phone concept retains the incident when push is unavailable. |

The desktop offers two-step emergency confirmation for demonstration. The intended watch uses a single cancellation control and automatic escalation. The 10-second browser interval makes the walkthrough repeatable. Hardware timing must be based on observed response, button reach, force and legibility.

## Design tools and evidence

The [Figma storyboard](https://www.figma.com/design/lB5Bhsu7uRiuXY0BfwVERg/FallGuard-HCI-Prototype?node-id=17-2) uses the project’s watch and phone artwork. Streamlit demonstrates the timed interaction without native phone push. The functional test results verify the desktop branches and document a late-cancellation timing gap. Heuristic inspection and WCAG criteria guide further checks. A clickable prototype and representative participant testing follow before interpreting usability outcomes.

## Appendix A — Research, empathy maps and personas

- [Research plan](../01_User_Research/Research_Plan.md) and [interview guide](../01_User_Research/Interview_Questions.md)
- [Margaret’s empathy map](../02_HCI_Analysis/Empathy_Maps/Empathy_Map_Margaret.md) and [David’s empathy map](../02_HCI_Analysis/Empathy_Maps/Empathy_Map_David.md)
- [Margaret’s persona](../02_HCI_Analysis/Personas/Persona_Margaret.md) and [David’s persona](../02_HCI_Analysis/Personas/Persona_David.md)
- [Problem statement](../02_HCI_Analysis/Problem_Statement.md)

## Appendix B — Journey maps and task models

- [Margaret’s as-is journey](../02_HCI_Analysis/As_Is_Journey_Maps/Journey_Margaret_AsIs.md) and [David’s as-is journey](../02_HCI_Analysis/As_Is_Journey_Maps/Journey_David_AsIs.md)
- [Margaret’s to-be journey](../02_HCI_Analysis/To_Be_Journey_Maps/Journey_Margaret_ToBe.md) and [David’s to-be journey](../02_HCI_Analysis/To_Be_Journey_Maps/Journey_David_ToBe.md)
- [Margaret’s as-is HTA](../03_Task_Analysis/As_Is_HTA/HTA_Margaret_AsIs.md) and [David’s as-is HTA](../03_Task_Analysis/As_Is_HTA/HTA_David_AsIs.md)
- [Margaret’s to-be HTA](../03_Task_Analysis/To_Be_HTA/HTA_Margaret_ToBe.md) and [David’s to-be HTA](../03_Task_Analysis/To_Be_HTA/HTA_David_ToBe.md)

## Appendix C — Interaction and evaluation

- [Requirements](../04_Requirements_and_To_Be_Design/Requirements_Document.md) and [user stories](../04_Requirements_and_To_Be_Design/User_Stories.md)
- [User flows](../05_Interaction_Design/User_Flows/User_Flow_FallAlert.md) and [state transition network](../05_Interaction_Design/STNs/STN_Alert_Flow.md)
- [Wireframes](../06_Wireframes/Wireframes_FallGuard.md) and [prototype specification](../06_Prototypes/High_Fidelity/Prototype_Specs.md)
- [Architecture](../07_System_Architecture/Architecture_Document.md) and [traceability workbook](../08_Implementation/Traceability_Matrix.xlsx)
- [Heuristic inspection](../08_Usability_Evaluation/Heuristic_Evaluation.md), [test results](../09_Evaluation/Test_Results.md) and [participant evaluation plan](../09_Evaluation/Evaluation_Plan.md)
