# Change Summary — Targeted Remediation, 2026-12-01

Branch: `remediation-2026-12-01` in every repo listed below.
The branch has **not been pushed** and no pull request has been created
yet — PR links are therefore TBD. Nothing has been merged to `main`.

Related reports (central repo, same branch):
[PORTFOLIO_REMEDIATION_REPORT.md](PORTFOLIO_REMEDIATION_REPORT.md),
[TEST_REPORT.md](TEST_REPORT.md),
[DEMONSTRATION_INDEX.md](DEMONSTRATION_INDEX.md).

## Cybersecurity-Engineering-Portfolio (central)

| Item | Detail |
|---|---|
| Branch | `remediation-2026-12-01` |
| Files created | `PORTFOLIO_REMEDIATION_REPORT.md`, `TEST_REPORT.md` (overwrites the master-audit version), `DEMONSTRATION_INDEX.md`, `CHANGE_SUMMARY.md` (this file) |
| Files changed | `CHANGELOG.md` ([1.3.0] entry), `README.md` (new "Demonstrations and Audit Documents" section linking the four reports) |
| Reason | Phase 15 deliverables for the targeted remediation; README navigation to the new documents |
| Tests performed | `python tools/check_links.py` — all 7 linked repositories verified; relative-link sweep over all 9 repos (60 links, 0 broken) |
| PR | TBD (not created) |

## mizanurhtx (profile)

| Item | Detail |
|---|---|
| Branch | `remediation-2026-12-01` |
| Files created | None |
| Files changed | `README.md` |
| Reason | Phase 5 — professional summary rewrite. "Building toward … roles" removed (0 occurrences); replaced with the brief's draft verbatim. Skills reorganised into 9 categories tagged Professional / Lab / Study. Google IT Support added to certifications. Palo Alto Networks labelled study-only. Purview dropped (appears in no repo). No years of experience, deployment, certification, or tool added. |
| Tests performed | Text verification only (`grep "Building toward"` = 0; draft summary present verbatim). No test suite in this repo. |
| PR | TBD (not created) |

## SIEM-Detection-Engineering

| Item | Detail |
|---|---|
| Branch | `remediation-2026-12-01` |
| Files created | `docs/demonstrations/detection-validation.md`, `tools/demo_detection.py`, `docs/demonstrations/negative-events.jsonl` |
| Files changed | `README.md` ("Detection Validation" section, linked) |
| Reason | Phase 7 — reproducible detection validation: 3 demos (encoded PowerShell T1059.001, suspicious DNS T1071.004, unusual cloud sign-in T1078) with input event, rule, conditions, expected/actual result, false-positive notes, MITRE mapping; negative cases 9/9 no alert. Sigma CLI conversion verified (pySigma 2.2.0, backend-splunk 3.0.1, sigma-cli 4.1.0). |
| Tests performed | `python -m pytest -q` — 10 passed in 0.20s; `python tools/demo_detection.py` — exit 0 |
| Known defect documented | Brute-force / password-spraying rules fire on a single EventID 4625 while their text requires >10 in 5 min (dataset max 8). Fix needs count aggregation + burst dataset — follow-up, not fixed this round. |
| PR | TBD (not created) |

## Azure-Cloud-Security-Lab

| Item | Detail |
|---|---|
| Branch | `remediation-2026-12-01` |
| Files created | `bicep/storage.bicep` (storage as a module), `docs/demonstrations/azure-validation.md` |
| Files changed | `bicep/main.bicep` (BCP037/BCP139 defect fixed), `terraform/main.tf` (private endpoint added — storage was unreachable with public access off), `README.md`, `TESTING.md`, `.github/workflows/ci.yml` (pinned Bicep build+lint step, v0.49.2) |
| Reason | Phase 8 — practical static validation without false deployment claims. Checkov 3.4.14: Terraform 38 passed / 3 failed, Bicep 5 passed / 2 failed, every finding with a written disposition. |
| Tests performed | `python -m pytest -q` — 8 passed in 0.03s; `terraform fmt -check` clean; `terraform validate` "Success!"; `bicep build` + `bicep lint` pass on both files (Bicep CLI 0.49.2) |
| PR | TBD (not created) |

## SOC-Operations-Dashboard

| Item | Detail |
|---|---|
| Branch | `remediation-2026-12-01` |
| Files created | `docs/demonstrations/dashboard-walkthrough.md` |
| Files changed | `README.md` (link to the walkthrough) |
| Reason | Phase 9 — end-to-end demonstration from the running app (KPIs 200 total / 124 open or investigating, severity filter, alert #1 detail + timeline, 404 for `/alerts/99999`), live-verified 2026-12-01. Screenshots verified not stale. |
| Tests performed | `python -m pytest -q` — 14 passed in 0.72s |
| Known limitation documented | No investigation-outcome function exists (no POST route/form); listed as future work, not simulated. |
| PR | TBD (not created) |

## AI-Cybersecurity-Automation

| Item | Detail |
|---|---|
| Branch | `remediation-2026-12-01` |
| Files created | `docs/demonstrations/ai-soc-workflow.md` |
| Files changed | `README.md` (link to the demo) |
| Reason | Phase 10 — end-to-end AI SOC workflow: synthetic alert through validation, enrichment, analysis, human gate, action approval/rejection, audit log, draft report. Evaluation: injection 9/9, benign 3/3, malformed 4/4, 0 failures. |
| Tests performed | `python -m pytest -q` — 38 passed in 0.05s |
| Known gaps documented | No test for invalid model output (no model output consumed by design); `enrich()` external-failure branch untested; no PII-redaction feature. Engine is deterministic rules; API provider disabled by default. |
| PR | TBD (not created) |

## Python-Security-Automation

| Item | Detail |
|---|---|
| Branch | `remediation-2026-12-01` |
| Files created | `docs/demonstrations/python-tools-demo.md` |
| Files changed | `README.md` (link in §11) |
| Reason | Phase 11 — demonstration script for the project that lacked one: setup, `bash scripts/run-samples.sh`, test suite, one tool by hand, with verbatim expected output. |
| Tests performed | `bash scripts/run-samples.sh` — "All six tools ran successfully."; `python -m pytest -q` — 56 passed in 0.15s |
| PR | TBD (not created) |

## Incident-Response-and-DFIR-Lab

| Item | Detail |
|---|---|
| Branch | `remediation-2026-12-01` |
| Files created | `docs/demonstrations/dfir-investigation-demo.md` |
| Files changed | `README.md` (link in §12c) |
| Reason | Phase 11 — demonstration script for the project that lacked one: setup, Scenario 01 timeline (13 events), full campaign timeline (102 events), test suite, IOC cross-check by hand. |
| Tests performed | `python tools/timeline_builder.py --scenario 01` — 13 events; full run — 102 events; `python -m pytest -q` — 6 passed in 0.08s |
| PR | TBD (not created) |

## SOC-Operations-and-Playbooks

| Item | Detail |
|---|---|
| Branch | `remediation-2026-12-01` |
| Files created | None |
| Files changed | None |
| Reason | No changes this round. The playbooks are documentation (reviewed, not exercised in a live incident) and each playbook says so. A tabletop walkthrough would be the honest next demonstration; it was not created this round. |
| Tests performed | `python -m pytest -q` — 7 passed in 0.03s (re-run for the test report) |
| PR | TBD (not created) |

## Verification summary (all repos)

- Tests re-run 2026-12-01: **139 passed, 0 failed, 0 skipped**
  (SOC 7, SIEM 10, DFIR 6, Python 56, Azure 8, AI 38, Dashboard 14).
- gitleaks 8.24.3: no leaks found in all 9 repos.
- pip-audit 2.10.1: no known vulnerabilities in all 7 requirements files.
- Relative links: 60 checked across all repos, 0 broken.
- Commit hashes: none — nothing has been committed to the branch yet
  (local working-tree changes only, to be pushed as `remediation-2026-12-01`).
