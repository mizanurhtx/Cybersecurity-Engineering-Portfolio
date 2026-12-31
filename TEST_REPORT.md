# Test Report — Portfolio Audit 2026-12-01

> Historical snapshot from December 1, 2026. For the current inventory and verification steps, see [Run and test the labs](VERIFY.md).

**Date:** 2026-12-01 (America/Chicago)
**Scope:** All 7 project repositories at https://github.com/mizanurhtx
**Result:** 139 tests passing, 0 failed, 0 skipped, 0 errors — verified by
running every suite locally. CI is green on the latest pushed heads for
the previously pushed changes; the CI hardening changes made in this
master audit are validated locally only and their GitHub runs are pending
the next push (see §5).

## 1. Test environment

- **OS:** Linux (VM)
- **Python:** 3.12.3
- **pytest:** 9.2.0
- **Ruff:** 0.17.6
- **Bandit:** 1.9.4
- **pip-audit:** 2.10.1
- **gitleaks:** 8.24.3
- **Terraform:** 1.9.8 (downloaded binary; `fmt` + `validate` only)
- **Node:** 24.22.1, **Playwright + Chromium headless shell** (render
  pipeline for screenshots/diagrams only — not a test tool)
- **Each repository has its own `.venv`** with the pinned dev
  requirements installed. Tests were run from the portfolio root as
  `<repo>/.venv/bin/python -m pytest <repo>/tests/ -q`.

No Docker, no Azure CLI, no LogScale tenant, and no live browser-based
visual check of Mermaid rendering on GitHub were available in this
environment. Those limitations are listed in §6.

## 2. Test results by repository

| Repository | Command | Passed | Failed | Skipped | Errors | Notes |
|---|---|---|---|---|---|---|
| SOC-Operations-and-Playbooks | `.venv/bin/python -m pytest tests/ -q` | 7 | 0 | 0 | 0 | Plus `tools/playbook_check.py` 12/12 playbooks passed; `tools/check_structure.py` all 12 have 24 sections; markdownlint 0 issues in 30 files |
| SIEM-Detection-Engineering | `.venv/bin/python -m pytest tests/ -q` | 10 | 0 | 0 | 0 | 7 validator tests + 3 structural tests. Plus `tools/sigma_validate.py` 15/15 rules passed; `tools/validate.py` 5/5 datasets passed; `test_detections.py` all PASS (auth 16, PowerShell 6, DNS 6, process 3, cloud MFA failures 4, unusual-country sign-ins 7) |
| Incident-Response-and-DFIR-Lab | `.venv/bin/python -m pytest tests/ -q` | 6 | 0 | 0 | 0 | Plus `tools/timeline_builder.py` 102 events; `tools/check_structure.py` all 8 scenarios have 17 sections; all evidence JSON/CSV files parse |
| Python-Security-Automation | `.venv/bin/python -m pytest tests/ -q` | 56 | 0 | 0 | 0 | Was 53; 3 new tests cover the file-integrity fixes (re-baseline over the same path, baseline exclusion, compare exclusion). `scripts/run-samples.sh` exit 0, "All six tools ran successfully" |
| Azure-Cloud-Security-Lab | `.venv/bin/python -m pytest tests/ -q` | 8 | 0 | 0 | 0 | Plus `tools/policy_validate.py` 3/3 policies passed; `tools/validate.py` all 3 policy definitions parse and are audit-only; Policy JSONs parse OK |
| AI-Cybersecurity-Automation | `.venv/bin/python -m pytest tests/ -q` | 38 | 0 | 0 | 0 | Plus evaluation harness re-run: 20/20 checks, 0 processing failures; `evaluation-report.md` byte-identical after re-run (deterministic); injection resistance 9/9 |
| SOC-Operations-Dashboard | `.venv/bin/python -m pytest tests/ -q` | 14 | 0 | 0 | 0 | Plus live server check: `/`, `/alerts`, `?severity=Critical`, `?status=Closed`, `?q=WS-`, `/alerts/1` all 200; `/alerts/99999` 404; `/static/style.css` 200. Generator run twice → byte-identical DBs; event_count mismatches 0 |
| **Total** | | **139** | **0** | **0** | **0** | |

## 3. Linting and static analysis

| Check | Command / tool | Result |
|---|---|---|
| Python lint | `ruff check src tests` (Python, AI) | All checks passed |
| Python formatting | `ruff format --check` (Python, AI) | Python: 10 files formatted, clean. AI: 19 files formatted, clean. (Python previously failed on 8 files; fixed in Round 1) |
| Security lint | `bandit -r src -ll` (Python, AI) | Exit 0, 0 issues |
| Terraform | `terraform fmt -check` and `terraform validate` (1.9.8) | Pass (recorded 2026-12-01; binary downloaded for the check) |
| Markdown | markdownlint (SOC) | 0 issues in 30 files |
| Links | `tools/check_links.py` (central) | All 7 project repos verified, exit 0, no warnings |
| Code fences | Fence parity check on edited `.md` files (DFIR, Azure) | Even counts everywhere |

## 4. Security scan results

| Scan | Tool / method | Scope | Result |
|---|---|---|---|
| Secret scan (working tree + local history) | gitleaks 8.24.3 | All 9 repositories | 0 findings |
| Secret scan (GitHub) | GitHub secret-scanning API | All 9 repositories | 0 open alerts |
| Dependency vulnerabilities | pip-audit 2.10.1 | Every requirements file and installed venv | No known vulnerabilities |
| `.env` files | Manual check | All 9 repositories | Only `AI-Cybersecurity-Automation/.env.example`, with an empty key value |
| Real IPs / emails in data | Manual check | All repositories | Only TEST-NET/documentation IP ranges; only the user's own mrahmanhtx@gmail.com |
| Python code audit | Manual review (Round 1) | Python-Security-Automation, AI-Cybersecurity-Automation | No hardcoded credentials, unsafe deserialization, command injection, path traversal, or insecure HTTP |

No real secret was found, so no revocation or history remediation was
needed. If a secret is ever found in future, do not print it: identify
the file and location only, revoke/rotate it, and note that deleting it
from the latest commit does not invalidate an exposed credential.

## 5. CI/CD status

GitHub Actions status on the latest pushed heads (verified via the API
on 2026-12-01):

- SOC-Operations-and-Playbooks: CI success, Markdown Lint success
  (previously failing — fixed in Round 1).
- SIEM-Detection-Engineering: CI success.
- Incident-Response-and-DFIR-Lab: CI success.
- Azure-Cloud-Security-Lab: CI success.
- Python-Security-Automation: CI success.
- AI-Cybersecurity-Automation: CI success.
- SOC-Operations-Dashboard: CI success.
- Cybersecurity-Engineering-Portfolio: CI success, Pages build and
  deployment success.

CI hardening made in this master audit (local only, not yet pushed):
`permissions: contents: read` on all 9 workflows; pytest steps added to
DFIR, Azure, and SOC CI; SIEM CI now installs from
`requirements-dev.txt`; `ruff format --check` added to Python CI;
pip-audit steps (blocking) added to Python, AI, and Dashboard CI; dev
pins made exact (pytest==9.2.0, ruff==0.17.6, bandit==1.9.4,
pyyaml==6.0.4, setuptools==80.9.0). All actions were already pinned to
major versions (checkout@v4, setup-python@v5, setup-terraform@v3,
markdownlint-cli2-action@v16). These changes must be pushed and their
workflow runs observed before they are claimed as green.

## 6. Limitations — what was NOT run or verified

- **No Docker.** The dashboard Docker image was never built. The
  Dockerfile and `DB_PATH` handling were fixed and documented, but the
  build is untested.
- **No Azure CLI / subscription.** Bicep templates were never built;
  Terraform was validated (`fmt` + `validate`) but never applied; no
  Entra ID, Defender for Cloud, or Key Vault exists.
- **No LogScale tenant.** The 6 LogScale queries were never executed;
  they remain labelled illustrative.
- **No browser-based visual check of Mermaid on GitHub.** Diagram fences
  are balanced and syntax was reviewed; nobody has opened a SOC playbook
  on GitHub and confirmed a decision tree renders.
- **No live-environment testing.** All data is synthetic. No production
  deployment exists and none is claimed.
- **No commit-by-commit history audit.** gitleaks scanned local history
  as present on disk; the scan does not cover history that exists only
  on GitHub outside the fetched refs.
- **CI runs for this round's workflow edits are pending the next push.**
  Local validation only (see §5).
- **Test counts are a snapshot.** 139 is the measured total on
  2026-12-01. Any future test added or removed changes the total; the
  profile and central README must be updated from a fresh run, not from
  memory.

## 7. How to reproduce

From the portfolio root, with each repository's `.venv` active (or using
the venv's Python directly):

```bash
SOC-Operations-and-Playbooks/.venv/bin/python -m pytest SOC-Operations-and-Playbooks/tests/ -q
SIEM-Detection-Engineering/.venv/bin/python -m pytest SIEM-Detection-Engineering/tests/ -q
Incident-Response-and-DFIR-Lab/.venv/bin/python -m pytest Incident-Response-and-DFIR-Lab/tests/ -q
Python-Security-Automation/.venv/bin/python -m pytest Python-Security-Automation/tests/ -q
Azure-Cloud-Security-Lab/.venv/bin/python -m pytest Azure-Cloud-Security-Lab/tests/ -q
AI-Cybersecurity-Automation/.venv/bin/python -m pytest AI-Cybersecurity-Automation/tests/ -q
SOC-Operations-Dashboard/.venv/bin/python -m pytest SOC-Operations-Dashboard/tests/ -q
```

Validators:

```bash
SOC-Operations-and-Playbooks/.venv/bin/python SOC-Operations-and-Playbooks/tools/playbook_check.py
SIEM-Detection-Engineering/.venv/bin/python SIEM-Detection-Engineering/tools/sigma_validate.py
Incident-Response-and-DFIR-Lab/.venv/bin/python Incident-Response-and-DFIR-Lab/tools/timeline_builder.py
Azure-Cloud-Security-Lab/.venv/bin/python Azure-Cloud-Security-Lab/tools/policy_validate.py
AI-Cybersecurity-Automation/.venv/bin/python AI-Cybersecurity-Automation/evaluations/evaluation.py
```

Expected results: 7, 10, 6, 56, 8, 38, 14 tests passed respectively
(139 total); validators 12/12, 15/15, 102 events, 3/3, 20/20.
