# Demonstration Index

Every reproducible demonstration in the portfolio, with its repo, what it
shows, and how to run it. All demonstrations use synthetic data only. No
video or social-media post is part of any demonstration.

## How to read this index

- **Run it** — the command, from the repo root, in that repo's `.venv`
  (`python -m venv .venv && .venv\Scripts\activate` on Windows,
  `source .venv/bin/activate` on Linux/macOS, then
  `python -m pip install -r requirements-dev.txt` where a requirements
  file exists).
- **Evidence** — the document with the verbatim expected output.
- **Status** — what the demonstration proves, and what it does not.

## 1. SIEM Detection Engineering

- **Demo doc:** [SIEM-Detection-Engineering/docs/demonstrations/detection-validation.md](../SIEM-Detection-Engineering/docs/demonstrations/detection-validation.md)
- **Runner:** `tools/demo_detection.py`
- **Run it:** `python tools/demo_detection.py`
- **Negative cases:** `docs/demonstrations/negative-events.jsonl`
  (9/9 produce no alert)
- **What it shows:** three detections against synthetic events —
  encoded PowerShell (T1059.001), suspicious DNS (T1071.004), unusual
  cloud sign-in (T1078). Each lists input event, rule, matching
  conditions, expected alert, actual result, false-positive
  considerations, and MITRE mapping.
- **Status:** static validation + synthetic-event execution. Sigma CLI
  conversion verified (pySigma 2.2.0, backend-splunk 3.0.1, sigma-cli
  4.1.0). **Not** executed in CrowdStrike Falcon LogScale (no tenant).
- **Known gap:** brute-force / password-spraying rules fire on a single
  EventID 4625 while their text requires >10 in 5 min; fix needs count
  aggregation + a burst dataset (follow-up, not hidden).

## 2. Azure Cloud Security Lab

- **Demo doc:** [Azure-Cloud-Security-Lab/docs/demonstrations/azure-validation.md](../Azure-Cloud-Security-Lab/docs/demonstrations/azure-validation.md)
- **Run it:**
  - `terraform fmt -check` (clean) and `terraform validate`
    ("Success!") in `terraform/` — Terraform 1.9.8
  - `bicep build bicep/main.bicep` and `bicep lint bicep/main.bicep` —
    Bicep CLI 0.49.2 (the same step is defined in CI, pinned to v0.49.2;
    it has not run on GitHub yet — the branch is unpushed)
  - `checkov -d terraform/` — 38 passed / 3 failed, each with a written
    disposition; `checkov -d bicep/` — 5 passed / 2 failed, CKV_AZURE_43
    documented as a false positive
- **What it shows:** the actual Terraform and Bicep configuration with
  real validation output — including the Bicep defect that was fixed
  (BCP037/BCP139, storage split into `bicep/storage.bicep`) and the
  Terraform private endpoint that was added.
- **Status:** static validation only. **No deployment** — no Azure
  subscription, no tenant touched, `terraform apply` never run.

## 3. SOC Operations Dashboard

- **Demo doc:** [SOC-Operations-Dashboard/docs/demonstrations/dashboard-walkthrough.md](../SOC-Operations-Dashboard/docs/demonstrations/dashboard-walkthrough.md)
- **Run it:** `python app.py`, then open http://127.0.0.1:5000
  (2-minute walkthrough script is in the doc)
- **Screenshots:** [SOC-Operations-Dashboard/docs/images/](../SOC-Operations-Dashboard/docs/images/)
  (queue full page, alert detail, pytest output — from the running app)
- **What it shows:** overview KPIs (200 total / 124 open or
  investigating), severity filter, alert #1 detail + timeline, 404 for
  `/alerts/99999`.
- **Status:** live-verified 2026-12-01 against the running Flask app
  with 200 seeded synthetic alerts (seed=42).
- **Known gap:** no investigation-outcome function exists (no POST
  route, no form). The walkthrough documents this instead of simulating
  it; the README lists it as future work.

## 4. AI Cybersecurity Automation

- **Demo doc:** [AI-Cybersecurity-Automation/docs/demonstrations/ai-soc-workflow.md](../AI-Cybersecurity-Automation/docs/demonstrations/ai-soc-workflow.md)
- **Run it:** `python -m pytest -q` (38 passed) and the evaluation in
  `evaluations/evaluation.py`
- **What it shows:** one synthetic alert through validation, enrichment,
  analysis, the human review gate, action approval/rejection, audit log,
  and draft report. Evaluation: injection 9/9, benign 3/3, malformed
  4/4, 0 failures.
- **Status:** the engine is deterministic rules; LocalProvider is a
  stub; ApiProvider is disabled by default (`generate` raises
  NotImplementedError). The human gate pauses by default and all 8
  BLOCKED_ACTIONS are rejected even when approved.
- **Known gaps:** no test for invalid model output (no model output is
  consumed by design), `enrich()` external-failure branch untested, no
  PII-redaction feature. **No live LLM** is used anywhere.

## 5. Python Security Automation

- **Demo doc:** [Python-Security-Automation/docs/demonstrations/python-tools-demo.md](../Python-Security-Automation/docs/demonstrations/python-tools-demo.md)
- **Run it:** `bash scripts/run-samples.sh` (Windows:
  `.\scripts\run-samples.ps1`), then `python -m pytest -q`
- **Screenshots:** [Python-Security-Automation/docs/images/](../Python-Security-Automation/docs/images/)
  (tools running, pytest 56 passed)
- **What it shows:** all six tools against bundled synthetic samples —
  file hash, IOC extraction, log analysis, IP reputation, report
  generation, file-integrity baseline + check — with verbatim output.
- **Status:** verified 2026-12-01 (56 passed in 0.15s).
- **Known gap:** IP reputation runs in local mode only (no external
  lookup; reputation always "unknown" for valid IPs).

## 6. Incident Response and DFIR Lab

- **Demo doc:** [Incident-Response-and-DFIR-Lab/docs/demonstrations/dfir-investigation-demo.md](../Incident-Response-and-DFIR-Lab/docs/demonstrations/dfir-investigation-demo.md)
- **Run it:**
  - `python tools/timeline_builder.py --scenario 01` (13 events)
  - `python tools/timeline_builder.py` (102 events merged across six
    evidence files)
  - `python -m pytest -q` (6 passed in 0.08s)
- **Screenshots:** [Incident-Response-and-DFIR-Lab/docs/images/](../Incident-Response-and-DFIR-Lab/docs/images/)
  (merged-timeline chart plotted from real `timeline_builder.py`
  output, pytest output)
- **What it shows:** the Scenario 01 phishing investigation timeline,
  the full campaign timeline, and an IOC cross-check by hand
  (`203.0.113.45` recurring across Scenarios 01, 05, 08).
- **Status:** verified 2026-12-01. All evidence is synthetic.
- **Known gap:** only Scenario 01 has a full worked investigation
  report; Scenarios 02–08 have briefs and evidence but no completed
  final report yet.

## 7. SOC Operations and Playbooks

- No demonstration document yet. The 12 playbooks are documentation
  (reviewed, not exercised in a live incident) and each playbook says so.
  The repo does have a runnable structure checker (`tools/check_structure.py`)
  and a 7-test pytest suite; both run in CI. A tabletop walkthrough
  would be the honest next demonstration — it is not claimed to exist.

## Screenshots — where they live

| Repo | Images |
|---|---|
| Central | `Cybersecurity-Engineering-Portfolio/docs/images/` (portfolio map render, dashboard queue screenshot) |
| SOC playbooks | `SOC-Operations-and-Playbooks/docs/images/` (workflow + phishing decision-tree renders, test output) |
| SIEM | `SIEM-Detection-Engineering/docs/images/` (architecture render, validator/detection output) |
| DFIR | `Incident-Response-and-DFIR-Lab/docs/images/` (timeline chart from real evidence, pytest output) |
| Python | `Python-Security-Automation/docs/images/` (terminal shots of run-samples.sh + pytest 56) |
| Azure | `Azure-Cloud-Security-Lab/docs/images/` (architecture render, validator/pytest output) |
| AI | `AI-Cybersecurity-Automation/docs/images/` (evaluation 20/20, pytest 38, architecture render) |
| Dashboard | `SOC-Operations-Dashboard/docs/images/` (running Flask app: queue full page, alert detail, pytest) |
| Profile | dashboard screenshot linked in the featured-projects table |

Every image is genuine output (app screenshot, terminal capture, or
verbatim Mermaid render). Nothing is AI-generated or mocked.
