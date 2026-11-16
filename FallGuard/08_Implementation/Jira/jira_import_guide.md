# FallGuard — Jira Import Guide

## Files to import

| File | What it contains | Import first? |
|---|---|---|
| `jira_epics_import.csv` | 9 Epics (EPIC-01 to EPIC-09) | **Yes — import this first** |
| `jira_issues_import.csv` | 40 Issues (Stories, Tasks, Bugs) | Import second |

> **Note on interview/research stories:** FG-001 and FG-003 (user interviews) are marked as pending in the import file. The research instruments were prepared but no real participant sessions have been conducted. Update these statuses in Jira to reflect your actual progress.

---

## Step-by-step Jira import

### Step 1 — Create the project

1. Go to your Jira workspace
2. Click **Projects** → **Create Project**
3. Choose **Scrum** template
4. Name: `FallGuard`
5. Key: `FG`
6. Click **Create**

### Step 2 — Add team members

1. Go to **Project Settings** → **Access**
2. Click **Add people**
3. Add yourself as **Admin**
4. Add your supervisor/instructor email (if known)

> You cannot add people without their email addresses. Use placeholder names in the import, then update later.

---

### Step 3 — Import Epics first

1. Go to your project backlog
2. Click **...** (more options) → **Import issues**  
   *OR* go to **Project Settings** → **Import**
3. Select **CSV**
4. Upload `jira_epics_import.csv`
5. **Field mapping:**

| CSV column | Map to Jira field |
|---|---|
| Summary | Summary |
| Issue Type | Issue Type |
| Priority | Priority |
| Description | Description |
| Labels | Labels (comma-separated) |

6. Click **Begin Import**
7. **Note the Epic names** that were created — you'll need them to link issues

---

### Step 4 — Import Issues

1. Repeat the import process with `jira_issues_import.csv`
2. **Field mapping:**

| CSV column | Map to Jira field |
|---|---|
| Summary | Summary |
| Issue Type | Issue Type |
| Priority | Priority |
| Description | Description |
| Story Points | Story Points (or "Story point estimate" in next-gen) |
| Labels | Labels |
| Epic Name | Epic Link (select the matching epic from Step 3) |
| Acceptance Criteria | Description (append) or custom field if available |

3. Click **Begin Import**

---

### Step 5 — Set up Sprints

After importing, create 5 sprints manually:

| Sprint | Name | Duration | Key Issues |
|---|---|---|---|
| Sprint 1 | Research & Analysis | 2 weeks | FG-001 to FG-008 |
| Sprint 2 | Requirements & Design | 2 weeks | FG-009 to FG-016 |
| Sprint 3 | ML & Backend | 2 weeks | FG-017 to FG-029 |
| Sprint 4 | Frontend & Testing | 2 weeks | FG-030 to FG-038 |
| Sprint 5 | Documentation | 2 weeks | FG-039 to FG-040 |

To create a sprint: **Backlog** → **Create sprint** → drag issues into it.

---

### Step 6 — Update statuses

The import creates all issues in **To Do** by default. Move them to the correct status:

- **Done:** FG-005 to FG-016 (HCI analysis and design), FG-017 to FG-035 (ML and frontend)
- **In Progress:** FG-037, FG-038 (evaluation)
- **To Do:** FG-001, FG-003 (interviews — pending real sessions), FG-039, FG-040 (final docs)

---

### Step 7 — Add custom labels

Add these labels to relevant issues for easy filtering:

- `pending` — issues requiring real participant involvement
- `ai-generated` — outputs created with AI assistance
- `accessibility` — WCAG-related tasks
- `hci` — all HCI artefact tasks

---

## Definition of Done

An issue is **Done** when:
- [ ] The deliverable file exists in the correct folder
- [ ] Content is complete (not just a template)
- [ ] It has been reviewed for accuracy
- [ ] Any [PENDING] sections are either filled or explicitly noted as requiring participant data

---

## Troubleshooting

| Problem | Solution |
|---|---|
| "Epic Link" field not available | In next-gen projects, use **Parent** instead of Epic Link |
| Story Points field not found | May be called "Story point estimate" in team-managed projects |
| Labels not importing | Enter them manually after import in bulk edit |
| Import fails on first row | Make sure the CSV has headers exactly as shown; no BOM characters |
| Duplicate issues created | Check if the project already has issues before re-importing |
