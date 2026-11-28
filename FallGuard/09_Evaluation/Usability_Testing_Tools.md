# FallGuard — Usability testing tools

FallGuard uses three different evaluation questions. Is the watch alert readable? Does the browser dashboard expose accessible controls? Can a caregiver find the right incident and acknowledge it? The tools below support the next evaluation phases. The existing functional checks and heuristic findings are recorded in [Test Results](Test_Results.md) and the [heuristic inspection](../08_Usability_Evaluation/Heuristic_Evaluation.md).

| Tool | FallGuard surface | Evidence to capture |
|---|---|---|
| Colour Contrast Analyser (CCA) | Watch timer and cancel instruction, mobile notification and acknowledgement text | Foreground and background colours, contrast ratio and applicable threshold |
| Lighthouse | Local Streamlit caregiver dashboard at desktop and mobile sizes | Accessibility audit findings by page state and viewport |
| UXtweak | Clickable Figma caregiver prototype | Task completion, elapsed time and the route taken to acknowledge an alert |

## Colour Contrast Analyser · Watch and phone readability

CCA measures how strongly foreground content stands out against its background. The static watch and phone artwork is ready for this check.

1. Open the alert artwork at its intended size. Enter the Figma colour values into CCA or sample solid foreground and background colours with its eyedroppers. Avoid sampling a softened edge of a letter.
2. Check the watch countdown and physical-button instruction first. On the phone, check the notification title, incident status and acknowledgement text.
3. Record the screen, element, colour pair and ratio. Use WCAG AA contrast as a design benchmark. Normal-size text generally needs 4.5:1 and qualifying large text needs 3:1.
4. Recheck changed colour pairs. Inspect text size and outdoor legibility separately on a physical watch when available.

[Vispero CCA documentation](https://vispero.com/lp/color-contrast-checker/) · [W3C contrast criterion](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

## Lighthouse · Accessibility checks on the running dashboard

Lighthouse is the automated browser check. It can flag issues such as low contrast or missing accessible names in the rendered Streamlit interface.

1. Start FallGuard locally and open Caregiver Dashboard in Chrome. Generate an escalated incident with the simulator so that the acknowledgement action is visible.
2. Open DevTools → Lighthouse. Select Accessibility and run an audit on the displayed state. Use Snapshot mode if available to preserve that state. Record the page, state and viewport alongside the report.
3. Check desktop and a narrow mobile viewport. Inspect keyboard focus, the acknowledgement flow and announcement of unexpected state changes manually. A mobile viewport here represents the web dashboard.
4. Save the audit findings, then rerun affected checks after changes. Treat the result as a page-specific automated check with manual follow-up.

[Chrome DevTools Lighthouse documentation](https://developer.chrome.com/docs/devtools/lighthouse)

## UXtweak · Caregiver task testing in Figma

UXtweak can record how someone moves through linked Figma screens. The current storyboard supplies the designs. Wire a staged notification to the incident and acknowledgement confirmation before running the task study.

1. Import the clickable Figma prototype into a Prototype Testing study. Use fictional details and start on the staged notification.
2. Use a neutral prompt such as “You received this message while away from your desk. Review what happened and show that you have seen it.”
3. Define success as arriving at the acknowledgement confirmation for the correct incident. Pilot the task, then capture completion, elapsed time and wrong turns during the planned evaluation phase.
4. Ask what the notification meant and what confirmed the response was saved. Test real push delivery and the watch's physical button separately on a later device build.

[Figma’s UXtweak integration guide](https://help.figma.com/hc/en-us/articles/13497478283287-UXtweak-and-Figma) · [UXtweak’s usability testing tools reference](https://www.uxtweak.com/usability-testing/tools-and-software/)
