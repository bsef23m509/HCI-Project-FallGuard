# FallGuard — Jira Import (3 steps)

## Step 1 — Create the project

Jira → **Projects → Create Project → Scrum → Name: FallGuard → Key: FG → Create**

---

## Step 2 — Import epics

1. Go to your project backlog → **… → Import issues → CSV**
2. Upload `jira_epics_import.csv`
3. Map fields:

| CSV column | Jira field |
|---|---|
| Summary | Summary |
| Issue Type | Issue Type |
| Priority | Priority |
| Description | Description |
| Labels | Labels |

4. Click **Begin Import**

---

## Step 3 — Import issues

1. Import again with `jira_issues_import.csv`
2. Same field mapping, plus:

| CSV column | Jira field |
|---|---|
| Story Points | Story Points |
| Epic Name | Epic Link (or Parent in next-gen projects) |

3. Click **Begin Import**
4. After import: select all issues → **Bulk Edit → Transition → Done**

---

## What you get

- 5 epics covering the full project scope
- 28 issues (tasks + 2 bugs) — all completed work
- All issues linked to their epic

No sprints, no pending research items, no evaluation templates.
