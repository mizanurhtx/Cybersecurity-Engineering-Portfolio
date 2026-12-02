# Portfolio Roadmap

**Last updated:** 2026-12-01 (America/Chicago)
**Scope:** The 7 project repositories plus the central portfolio repository
at https://github.com/mizanurhtx

This roadmap is based on the actual state of the repositories as audited
on 2026-12-01. It lists no artificial deadlines. Planned work is labelled
planned; nothing planned is described as completed. Statuses used:
**Completed** (done and verified), **In progress** (work started, not
finished), **Planned** (agreed next step, not started), **Experimental**
(being tried, outcome unknown), **Blocked** (cannot proceed without
something outside this project).

Priorities follow the master audit: Priority 1 — SIEM detection
engineering, Python security automation, incident response and DFIR, SOC
operations dashboard. Priority 2 — AI cybersecurity automation, Azure
security engineering, SOC incident response playbooks.

---

## Priority 1

### 1. SIEM Detection Engineering (`SIEM-Detection-Engineering`)

- **Current status:** Functional but needs improvement.
- **Implementation:** 15 Sigma rules (valid YAML, real ATT&CK IDs),
  6 CrowdStrike LogScale queries (labelled illustrative, never executed),
  6 threat hunts, 5 synthetic JSONL datasets, Sigma validator, detection
  tests. 10 pytest tests passing. CI green.
- **Technical gaps:**
  - LogScale CQL never executed against a real tenant.
  - No live SIEM integration; all matching is against synthetic data.
  - Coverage is 14 techniques across 9 tactics; no coverage target has
    been set.
- **Next milestone:** Execute the 6 LogScale queries against a real
  tenant (or a trial tenant) and record the results, or document that
  the queries remain illustrative by design.
- **Required tools:** A CrowdStrike LogScale tenant (trial or lab), or a
  Sigma-compatible SIEM for the same rules.
- **Validation method:** Query output captured and compared with the
  expected matches in `test_detections.py`; update TESTING.md with the
  measured results.
- **Definition of done:** At least the 6 queries have a recorded
  execution result (pass/fail per query) in TESTING.md, or the README
  states explicitly that they are illustrative and will not be executed.

### 2. Python Security Automation (`Python-Security-Automation`)

- **Current status:** Complete and verified — the strongest repository in
  the portfolio.
- **Implementation:** 6 stdlib-only defensive tools, 56 pytest tests,
  Ruff check and format clean, Bandit 0 issues, `run-samples.sh`
  verified, pip-audit clean, CI green.
- **Technical gaps:**
  - The GitHub repository description still says "53 tests passing"
    (the suite is 56).
  - No type hints across the tools; no `py.typed` marker.
  - Sample datasets are small (tens of events); no larger synthetic
    dataset for performance sanity.
- **Next milestone:** Fix the repo description to 56 tests; add type
  hints to the public functions of the six tools.
- **Required tools:** Python 3.12, pytest, Ruff, Bandit (all already in
  the dev requirements).
- **Validation method:** `pytest -q` (56+ tests), `ruff check`,
  `ruff format --check`, `bandit -r src -ll`, `pip-audit`.
- **Definition of done:** Description reads 56 tests; `mypy --strict`
  or an agreed subset passes on the tools (or the decision not to add
  typing is recorded in TESTING.md).

### 3. Incident Response and DFIR Lab (`Incident-Response-and-DFIR-Lab`)

- **Current status:** Functional but needs improvement.
- **Implementation:** 8 scenarios (17 sections each), synthetic evidence
  (102 merged events), timeline builder, 1 full incident report
  (Scenario 01), 6 pytest tests passing, CI green.
- **Technical gaps:**
  - Full incident reports exist only for Scenario 01; scenarios 02–08
    end with a summary section.
  - No raw forensic artefacts (no Sysmon XML, PCAP, disk or memory
    image) — only CSV/JSONL summaries.
  - No scenario has been executed end-to-end in a VM.
- **Next milestone:** Write full incident reports for scenarios 02 and
  03, following the Scenario 01 report as the template.
- **Required tools:** The existing timeline builder and evidence files;
  optionally a Windows VM with Sysmon to generate one real artefact set.
- **Validation method:** `check_structure.py` (17 sections per scenario),
  evidence parse checks, pytest 6 passed.
- **Definition of done:** Scenarios 02 and 03 have full reports matching
  the Scenario 01 format, with every cited event present in the evidence
  files.

### 4. SOC Operations Dashboard (`SOC-Operations-Dashboard`)

- **Current status:** Functional but needs improvement.
- **Implementation:** Flask alert-queue app, 200 synthetic alerts,
  KPIs, severity/status/search filters, alert detail with timeline,
  14 pytest tests passing, CI green, real screenshots in the README.
- **Technical gaps:**
  - Docker image never built (no Docker in the environment).
  - No authentication — by design for a synthetic-data demo; the app
    must not be exposed publicly with real data.
  - No screenshot of the filtered/search views.
- **Next milestone:** Build the Docker image on a machine with Docker
  and record the build result.
- **Required tools:** Docker; the existing Dockerfile (already fixed to
  honour `DB_PATH`).
- **Validation method:** `docker build -t soc-dashboard .` succeeds;
  `docker run` serves the queue page; pytest 14 passed.
- **Definition of done:** The README's Docker section records a
  successful build with date and image size, or records that the build
  was attempted and failed with the exact error.

---

## Priority 2

### 5. AI Cybersecurity Automation (`AI-Cybersecurity-Automation`)

- **Current status:** Functional but needs improvement.
- **Implementation:** 6 modules (alert summariser, phishing analyser, TI
  enrichment, investigation assistant, report generator, orchestrator),
  schemas, datasets, prompts, evaluation harness (20/20 checks, 0
  processing failures), injection resistance 9/9, human approval gate
  with 8 blocked actions, 38 pytest tests passing, CI green.
- **Technical gaps:**
  - The API provider is a stub — local mode only; `.env.example` has an
    empty key and no code loads `.env`.
  - Evaluation is synthetic; no measurement against a real model or
    real alert stream.
  - No measurement of summarisation quality beyond the rule-based
    checks (no human-rated sample).
- **Next milestone:** Decide whether the provider stays a stub (document
  the decision) or wire one real provider behind the existing interface
  with the human gate untouched.
- **Required tools:** A provider API key (only if the real-provider
  option is chosen) — never commit a key; use environment variables.
- **Validation method:** Evaluation harness re-run (20/20); injection
  test set re-run (9/9); pytest 38 passed.
- **Definition of done:** Either the README records "provider is a stub
  by design" with the reason, or one provider is wired in, the human
  gate still blocks the 8 actions, and the evaluation still passes.

### 6. Azure Cloud Security Lab (`Azure-Cloud-Security-Lab`)

- **Current status:** Partially implemented.
- **Implementation:** Landing-zone, identity, network, and logging
  design documents; RBAC/MFA/Conditional Access/PIM; 3 validated Policy
  JSONs; Terraform examples (`fmt` + `validate` pass with Terraform
  1.9.8); Bicep examples; PowerShell posture checklist; assessment
  checklist; policy validator; 8 pytest tests passing; CI green.
- **Technical gaps:**
  - Terraform was validated but never applied — no subscription.
  - Bicep templates never built — no Azure CLI in the environment.
  - No live tenant: no Entra ID, no Defender for Cloud, no Key Vault.
- **Next milestone:** Build the Bicep templates with `az bicep build`
  and record the result in TESTING.md.
- **Required tools:** Azure CLI (with Bicep) on any machine; no
  subscription needed for a build check.
- **Validation method:** `az bicep build` on each template; `terraform
  validate`; pytest 8 passed.
- **Definition of done:** Every Bicep template has a recorded build
  result in TESTING.md. Applying Terraform to a real subscription is a
  separate, explicitly approved step and is **not** part of this
  milestone.

### 7. SOC Operations and Playbooks (`SOC-Operations-and-Playbooks`)

- **Current status:** Functional but needs improvement.
- **Implementation:** 12 playbooks (24 sections each), severity and
  escalation matrices, 5 templates, 3 synthetic cases, playbook checker
  (12/12), structure check, 7 pytest tests passing, CI green (including
  markdown-lint, which previously failed).
- **Technical gaps:**
  - Mermaid decision-tree rendering on GitHub not visually confirmed
    (fences balanced, syntax reviewed).
  - No playbook has been exercised in a tabletop or a lab run.
  - The 3 synthetic cases cover only a subset of the 12 playbooks.
- **Next milestone:** Visually confirm the Mermaid diagrams render on
  GitHub and record the result in TESTING.md.
- **Required tools:** A browser; the published repository pages.
- **Validation method:** Open one playbook on GitHub, confirm the
  decision tree renders, record the date; `playbook_check.py` 12/12.
- **Definition of done:** TESTING.md records the visual confirmation
  with a date, or records the exact rendering problem found.

---

## Central portfolio and profile

### 8. Central portfolio (`Cybersecurity-Engineering-Portfolio`)

- **Current status:** Documentation only (plus a verified link checker
  and a live Pages site).
- **Implementation:** Central README with all 7 projects, architecture
  diagram (Mermaid + rendered image), Pages site, `check_links.py`,
  `PORTFOLIO_AUDIT.md`, `REMEDIATION_REPORT.md`, `ROADMAP.md` (this
  file), `TEST_REPORT.md`.
- **Technical gaps:** None outstanding except keeping the project table
  in sync with the repositories (test counts, statuses) after every
  change.
- **Next milestone:** Re-verify all README links and the Pages site
  after the next push (`check_links.py`, Pages build).
- **Validation method:** `tools/check_links.py` exit 0; Pages build
  success on GitHub.
- **Definition of done:** Link check passes and the site renders the
  current project list.

### 9. Profile README (`mizanurhtx`)

- **Current status:** Documentation only.
- **Implementation:** Profile README with headline, skills, 6 pinned
  projects (see below), featured-projects table with the dashboard
  screenshot, language stats table.
- **Technical gaps:**
  - Language stats are a static 2026-12-01 snapshot and will drift.
  - Pins do not yet follow the preferred order (Issue D):
    1. Cybersecurity-Engineering-Portfolio, 2. SIEM-Detection-Engineering,
    3. AI-Cybersecurity-Automation, 4. Python-Security-Automation,
    5. SOC-Operations-Dashboard, 6. Incident-Response-and-DFIR-Lab.
  - Pins cannot be changed via API — this needs the user in the GitHub
    UI or an approved browser session.
- **Next milestone:** Apply the preferred pin order and refresh the
  language stats from the GitHub API.
- **Validation method:** Live profile page shows the six pins in order;
  language percentages recomputed from API data.
- **Definition of done:** Pins verified on the live profile; stats table
  dated with the refresh date.

---

## Blocked items (cannot proceed without something external)

| Item | Blocked by |
|---|---|
| Execute LogScale CQL against a real tenant | A CrowdStrike LogScale tenant (trial or lab) |
| Apply Terraform / use a live Azure tenant | An Azure subscription and explicit user approval |
| Build the dashboard Docker image | A machine with Docker |
| Change profile pins via automation | GitHub API does not support pin changes; needs the UI or a browser session |
| Any production deployment claim | There is no production deployment; do not claim one |

## What this roadmap deliberately does not contain

- No new repositories. The seven projects cover the portfolio; new
  work goes into closing the gaps above.
- No deadlines. Dates are recorded when work is verified, not promised
  in advance.
- No "complete" label for work that is only planned. The statuses above
  are the audit's measured state, not a target.
