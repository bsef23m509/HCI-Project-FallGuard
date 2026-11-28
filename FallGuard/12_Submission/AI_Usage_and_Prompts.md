# FallGuard — AI usage and prompt record

**Student:** M. Adil Nadeem · BSEF23M509\
**Edition:** 28 November 2026

## How AI was used

Claude Code and Codex assisted across development and documentation. The student supplied the project brief, decided how the demo should behave, tried the browser flow, directed revisions to the watch and phone design, and selected the separate minimalist presentation. AI assisted with code, interface drafts, design artefacts, testing scripts, document conversion and editing. AI-generated persona and empathy-map statements describe illustrative scenarios.

| Work | AI assistance and resulting evidence |
|---|---|
| Initial project | The workspace’s initial_master_prompt.txt supplied the original brief. Claude Code assisted with the local replay workflow, classifier scaffold, FastAPI, Streamlit, SQLite and initial HCI documents. |
| Scope correction | Codex checked the one-hot file layout and distinguished the source dataset from the legacy demo adapter. It removed the earlier interpretation’s misleading model performance claims. The bundled classifier remains an unvalidated demo trigger. |
| HCI and interface design | AI helped structure the scenario-based artefacts, variation profiles and traceability, create the static watch and phone storyboard, and document the intended incident-specific push requirement. |
| Testing and troubleshooting | AI helped run isolated desktop tests, correct the duplicate Streamlit width argument and reproduce the late-cancellation edge case. See the functional test results for the observed evidence. |
| Submission materials | AI helped write and format the documents, produce the separate minimalist PowerPoint, and align Word, PDF and workbook outputs with the course guideline. |

## Prompt record

The complete original development prompt is in [initial_master_prompt.txt](../../initial_master_prompt.txt). The earlier project log recorded requests to inspect the supplied dataset and [sisfall_reference_kaggle.ipynb](../../sisfall_reference_kaggle.ipynb) before assuming preprocessing, build the Logistic Regression demonstration, redesign Streamlit as a multi-page app, reduce the replay sequence for a practical demonstration, navigate to monitoring when an alert is staged and show the caregiver note after acknowledgement. Those earlier requests are summarised here.

| Later request | Work it directed |
|---|---|
| “for watch as we making for elderly so we should make interface better suited for them” | Larger watch countdown, clear one-button cancellation and observable state feedback. |
| “for personas, teacher said don't use typical like caregiver, elderly, explian the further variations in them too” | Two detailed personas and comparison scenarios for ability, device familiarity and caregiving arrangements. |
| “mobile notifications and alerts will still be a crucial part” | FR-20 as a core intended mobile requirement. Specify cancellation suppression and opening the relevant incident. |
| “frontend not working...” with a traceback identifying a repeated width argument | Fix and verify rendering of the caregiver table and the local alert flow. |
| “make separate covering everything of the project and make it minimilistic” | Create a separate deck with the working demo, design concepts, evidence and source notes. |
| “review all and fix content inconsistencies” and “cover both real scenario (watch and mobile) and desktop simulation” | Reconcile research, design, architecture, test results, final documents and traceability against the supplied lifecycle. |

## Evidence boundaries

The functional results come from executed local tests. The heuristic findings are an inspection of the design and demo. Participant interviews, observations, SUS outcomes, real detection performance and live notification latency have not been produced. The Figma storyboard is static, and the proposed watch hardware and mobile delivery are future implementation. The demo video is deferred.
