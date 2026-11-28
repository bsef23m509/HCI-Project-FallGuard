# FallGuard Jira Milestone View

Use the [live Jira milestone filter](https://fall-detection-hci.atlassian.net/issues/?jql=project%20%3D%20SCRUM%20AND%20labels%20%3D%20fallguard-milestone%20ORDER%20BY%20key%20ASC) to review the 13 completed milestones and open submission handoff. The filter selects issues labeled fallguard-milestone in SCRUM.

The CSV files describe the same milestones. They can seed a separate Jira project if needed. Import parent epics before child stories. Import the submission handoff after its parent story. Map Summary, Issue Type, Description, Labels, Status and the parent association using the new project’s import fields.

The source project already contains the live milestones. Importing the CSVs there would create duplicates. Status reflects completed artefacts and the open submission handoff. SCRUM-18 records interactive Figma wiring and live mobile push as follow-up work. Participant interviews and usability sessions are future study activities.
