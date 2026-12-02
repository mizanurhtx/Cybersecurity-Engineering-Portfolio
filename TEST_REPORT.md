# Test Report — Targeted Remediation, 2026-12-01

Branch: `remediation-2026-12-01` (not merged; PRs not yet created).
Review date: 2026-12-01 (America/Chicago).

This report overwrites the master-audit TEST_REPORT.md with this round's
results. Every test below was executed on 2026-12-01; nothing is carried
forward as a claim without a run behind it. Earlier Dec 1 scanner results
that were not re-run this round are labelled as such.

## 1. Environment

| Item | Version |
|---|---|
| OS | Linux (build host) |
| Python | 3.12.3 |
| pytest | 9.2.0 |
| Ruff | 0.17.6 |
| Bandit | 1.9.4 |
| pip-audit | 2.10.1 |
| gitleaks | 8.24.3 |
| Terraform | 1.9.8 |
| Bicep CLI | 0.49.2 |
| Checkov | 3.4.14 |
| pySigma / backend-splunk / sigma-cli | 2.2.0 / 3.0.1 / 4.1.0 |

Each repo has its own `.venv`; dependencies were installed from that
repo's pinned requirements file. The exact commands are in §2.

## 2. Test suites — all re-run this round

| Repo | Command | Passed | Failed | Skipped | Errors | Time |
|---|---|---|---|---|---|---|
| SOC-Operations-and-Playbooks | `python -m pytest -q` | 7 | 0 | 0 | 0 | 0.03s |
| SIEM-Detection-Engineering | `python -m pytest -q` | 10 | 0 | 0 | 0 | 0.20s |
| Incident-Response-and-DFIR-Lab | `python -m pytest -q` | 6 | 0 | 0 | 0 | 0.08s |
| Python-Security-Automation | `python -m pytest -q` | 56 | 0 | 0 | 0 | 0.15s |
| Azure-Cloud-Security-Lab | `python -m pytest -q` | 8 | 0 | 0 | 0 | 0.03s |
| AI-Cybersecurity-Automation | `python -m pytest -q` | 38 | 0 | 0 | 0 | 0.05s |
| SOC-Operations-Dashboard | `python -m pytest -q` | 14 | 0 | 0 | 0 | 0.72s |
| **Total** | | **139** | **0** | **0** | **0** | |

No test failed. No test was skipped. No test assertion was changed to
obtain these counts. CI runs the same `python -m pytest -q` command in
every repo (SOC and SIEM gained their pytest steps in the master audit;
verified green on `main` after the Dec 1 merge).

### What the suites cover

- **Python (56):** unit, edge-case, invalid-input, and error-handling
  tests for all six tools, including the file-integrity re-baseline fix
  (3 tests added Dec 1; the earlier "53 tests" count was the pre-fix
  total and is now historical only).
- **AI (38):** orchestrator, schemas, summarizer, phishing analyzer,
  injection resistance (9/9), malformed input (4/4), benign input (3/3).
- **SIEM (10):** Sigma rule structure, detection logic, and the demo
  detection runner against synthetic + negative events (9/9 no alert).
- **Azure (8):** policy JSON parsing and validator checks.
- **Dashboard (14):** routes, severity filter, alert detail + timeline,
  404 handling.
- **DFIR (6):** timeline builder merging, sorting, scenario filtering.
- **SOC (7):** playbook structure checks.

## 3. Demonstration runs (this round)

| Demo | Command | Result |
|---|---|---|
| Python tools | `bash scripts/run-samples.sh` | All six tools ran successfully (verbatim output in `docs/demonstrations/python-tools-demo.md`) |
| DFIR timeline | `python tools/timeline_builder.py --scenario 01` | 13 events; full run 102 events merged across six evidence files |
| SIEM detection | `python tools/demo_detection.py` | Exit 0; 3 demos + 9/9 negative cases with no alert |
| Azure validation | `terraform fmt -check`, `terraform init -backend=false`, `terraform validate`, `bicep build`, `bicep lint` | fmt clean; validate "Success!"; Bicep build+lint pass on both files |
| Dashboard walkthrough | `python app.py`, then browser/curl checks | KPIs 200 total / 124 open or investigating; severity filter; alert #1 detail + timeline; 404 for `/alerts/99999` |
| AI SOC workflow | evaluation + workflow run | Injection 9/9, benign 3/3, malformed 4/4, 0 failures |

## 4. Scanner results

### Re-run this round

| Tool | Version | Command | Result |
|---|---|---|---|
| gitleaks | 8.24.3 | `gitleaks dir <repo>` × 9 repos | **No leaks found** in every repo |
| pip-audit | 2.10.1 | `pip-audit -r <requirements file>` × 7 files | **No known vulnerabilities found** in every file |

### From the Dec 1 master audit (not re-run this round)

| Tool | Version | Result |
|---|---|---|
| gitleaks (working tree + local history) | 8.24.3 | 0 findings |
| GitHub secret-scanning API (all 9 repos) | — | 0 open alerts |
| pip-audit (all requirements files + installed venvs) | 2.10.1 | No known vulnerabilities |

Note: the Azure CI workflow gained a pinned Bicep build+lint step this
round. That step has been verified locally with the standalone Bicep CLI
0.49.2, but it has **not run on GitHub yet** — the remediation branch
has not been pushed, so no CI run exists for it. It will be proven by
the PR when it is opened. Nothing else in the dependency or workflow
files changed since the master audit.

### Azure static validation (this round, Phase 8)

| Tool | Version | Command | Result |
|---|---|---|---|
| Checkov (Terraform) | 3.4.14 | `checkov -d terraform/` | 38 passed, 3 failed — all 3 with written dispositions (CKV_AZURE_33 scanner limitation, CKV_AZURE_206 LRS accepted lab choice, CKV2_AZURE_1 CMK future work) |
| Checkov (Bicep) | 3.4.14 | `checkov -d bicep/` | 5 passed, 2 failed — CKV_AZURE_43 documented as a false positive (see `docs/demonstrations/azure-validation.md`) |
| Terraform | 1.9.8 | `terraform fmt -check`, `terraform validate` | fmt clean; validate "Success!" |
| Bicep CLI | 0.49.2 | `bicep build`, `bicep lint` on both files | Pass |

### Sigma (this round, Phase 7)

| Tool | Version | Result |
|---|---|---|
| pySigma / backend-splunk / sigma-cli | 2.2.0 / 3.0.1 / 4.1.0 | Sigma CLI conversion verified; rules validated against synthetic events |

### Not run

- **CodeQL** — not run; needs code-scanning setup. Not claimed as passed.
- **Docker** — no Docker in this environment; the dashboard image was
  never built. Not claimed as verified.
- **Bicep deployment / `terraform apply`** — never run; no Azure
  subscription. Static validation only.
- **LogScale execution** — no tenant; Sigma rules validated statically
  and against synthetic events only.

## 5. CI status

All 8 repos with workflows are **green on `main`** after the Dec 1
master-audit merge (PR #1 in each repo, verified by head SHA), including
the SOC markdown-lint workflow (its fix confirmed working after two
earlier failures). The profile repo has no workflows. The
`remediation-2026-12-01` branch has not been pushed, so its CI has not
run yet — that is expected and will be proven by the PRs when they are
opened.

## 6. Limitations

- **No Docker** in this environment: the dashboard image was not built.
- **No Azure CLI / subscription / tenant**: Bicep was validated with the
  standalone Bicep CLI; Terraform was validated, never applied; no
  resource was created.
- **No LogScale tenant**: Sigma rules were validated with the Sigma CLI
  and synthetic events, not executed in CrowdStrike Falcon LogScale.
- **No live LLM provider**: the AI engine is deterministic rules; the
  API provider is disabled by default.
- **Local git history is squashed**: each repo's local `.git` holds a
  single commit (the publish helper pushes one commit per update), so a
  local history scan covers one snapshot. The published history is
  covered by GitHub's secret-scanning API (0 open alerts).
- **Test counts are environment-specific** in one narrow sense: they are
  the counts for the pinned dependency versions in each repo's
  requirements file (pytest 9.2.0 etc.). A different pytest version
  could collect differently; the pins are exact, so the counts are
  reproducible from the pinned files.
- **No test was run for invalid model output** in the AI repo (no model
  output is consumed by design) and the `enrich()` external-failure
  branch is untested. Both are documented gaps, not hidden ones.
