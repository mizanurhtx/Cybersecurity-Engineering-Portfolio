# Portfolio Remediation Report — Targeted Remediation, 2026-12-01

Working branch: `remediation-2026-12-01` (not merged; PRs not yet created).
Review date: 2026-12-01 (America/Chicago). All findings below were
re-checked against the live repositories on that date — nothing in this
report is carried forward from the earlier review without verification.

Companion documents: [TEST_REPORT.md](TEST_REPORT.md) (all test and
scanner results), [DEMONSTRATION_INDEX.md](DEMONSTRATION_INDEX.md)
(every demonstration and how to run it), [CHANGE_SUMMARY.md](CHANGE_SUMMARY.md)
(per-repo change list), [ROADMAP.md](ROADMAP.md) (milestones),
[PORTFOLIO_AUDIT.md](PORTFOLIO_AUDIT.md) (master-audit inventory).

## 1. Findings re-checked — verdicts

| # | Finding from the earlier review | Verdict on re-check | Action |
|---|---|---|---|
| 1 | Python test counts differ: repo description 53, README 56 | **Already closed** — re-ran the suite 2026-12-01: 56 passed, 0 failed. Repo description and README both say 56 (description fixed during the Dec 1 master audit). No change needed this round. | None |
| 2 | AI README refers to a workflow run dated Dec 2, 2026, although the review was Dec 1 | **Already closed** — timezone artifact, not a fabricated run. The CI run genuinely happened 2026-12-02 00:03 UTC = 2026-12-01 18:03 CST. All 16 mentions across the Python and AI repos were reworded to Dec 1 CST with the UTC note during the master audit. No future-dated claim remains. | None |
| 3 | Central README references ROADMAP.md, not visible in the root listing | **Already closed** — `ROADMAP.md` now exists in the central repo on `main`, and the README links it with a working relative link. Verified: link resolves. | None |
| 4 | Central repo missing from pinned repositories | **Already closed** — pins set via the browser 2026-12-01 ~11:24 PM, verified after reload: 1 Cybersecurity-Engineering-Portfolio, 2 SIEM-Detection-Engineering, 3 AI-Cybersecurity-Automation, 4 Python-Security-Automation, 5 SOC-Operations-Dashboard, 6 Incident-Response-and-DFIR-Lab. | None — see open decision in §6 |
| 5 | Profile summary says "Building toward … roles" | **Confirmed and fixed this round** — the phrase is gone (0 occurrences). See §2. | Fixed |
| 6 | Projects need stronger technical evidence | **Confirmed and fixed this round** — six demonstration documents now exist, one per project (SIEM, Azure, dashboard, AI, Python, DFIR), all linked from their READMEs. See §3. | Fixed |
| 7 | SIEM and Azure disclose limitations around live integrations and deployments | **Confirmed; validation improved this round without false deployment claims** — SIEM detection validation + Sigma CLI conversion verified; Azure Bicep defect fixed, Terraform private endpoint added, Checkov run with documented dispositions. No deployment claimed anywhere. See §3. | Fixed (validation); limitations remain disclosed |
| 8 | SOC dashboard lacks a clear end-to-end demonstration | **Confirmed and fixed this round** — live-verified walkthrough with screenshots from the running app. One step (investigation outcome) is documented as not implemented, not simulated. See §3. | Fixed |

## 2. Profile summary rewrite (Phase 5)

File: `mizanurhtx/README.md` (profile repo).

- The sentence "Building toward Cybersecurity Engineering, Tier 2/3 SOC,
  Detection Engineering, Cloud Security, and AI Cybersecurity Automation
  roles." is removed. Verified: `grep "Building toward"` returns 0
  matches.
- Replaced with the brief's draft, verbatim: "Cybersecurity professional
  with experience in security operations, endpoint protection, vulnerability
  management, and security investigations. Focused on SOC operations,
  incident response, detection engineering, cloud security, and AI-assisted
  security automation. Building and validating practical cybersecurity
  projects covering security monitoring, detection logic, defensive
  automation, and incident investigation."
- Skills reorganised into 9 categories — Security Operations, Endpoint
  Security, SIEM and Detection Engineering, Incident Response and DFIR,
  Vulnerability Management, Cloud Security, Identity and Access
  Management, Python and Security Automation, AI Cybersecurity — each item
  tagged Professional / Lab / Study so nothing is presented as
  professional experience merely because it appears in a repository.
- Google IT Support added to certifications (it was missing; the user
  holds it).
- Palo Alto Networks is on the study-only line. It is mentioned in the
  central README, so it is not invented — but it is labelled study-only,
  not professional experience.
- Purview dropped: it appears in no repository, so listing it would be an
  unsupported claim.
- No years of experience, production deployment, certification, or tool
  was added. The summary states only what the profile and the projects
  evidence.

## 3. Technical evidence added this round (Phases 7–11)

### SIEM Detection Engineering

- `docs/demonstrations/detection-validation.md` — "Detection Validation"
  section added to the README, linked from it.
- `tools/demo_detection.py` — runs the detection logic against synthetic
  events; exit 0, verified 2026-12-01.
- `docs/demonstrations/negative-events.jsonl` — negative cases: 9/9
  produce no alert.
- Three demonstrations: encoded PowerShell (T1059.001), suspicious DNS
  (T1071.004), unusual cloud sign-in (T1078). Each shows input event,
  rule, matching conditions, expected alert, actual result,
  false-positive considerations, and MITRE mapping.
- Sigma CLI conversion verified: pySigma 2.2.0, backend-splunk 3.0.1,
  sigma-cli 4.1.0.
- Static validation is distinguished from SIEM execution throughout: no
  rule is claimed to have run in CrowdStrike Falcon LogScale (no tenant
  was available).

**Genuine defect found and documented, not fixed:** the
brute-force/password-spraying rules fire on a single EventID 4625 while
their text requires more than 10 failures in 5 minutes (the dataset
maximum is 8). Fixing it needs count aggregation plus a burst dataset.
Recorded as a follow-up in §6, not papered over.

### Azure Cloud Security Lab

- Real Bicep defect fixed: BCP037/BCP139 — storage split into
  `bicep/storage.bicep` as a module.
- Terraform private endpoint added: the storage account was unreachable
  with public access off and no endpoint.
- Checkov 3.4.14: Terraform 38 passed / 3 failed; Bicep 5 passed /
  2 failed. Every remaining finding has a written disposition:
  CKV_AZURE_33 (scanner limitation), CKV_AZURE_206 (LRS accepted lab
  choice), CKV2_AZURE_1 (customer-managed keys = future work),
  CKV_AZURE_43 (false positive). Nothing was silenced to get a pass.
- Bicep CLI 0.49.2 `build` + `lint` pass on both Bicep files, verified
  live. Terraform 1.9.8 `fmt -check` clean, `validate` "Success!".
- CI now has a pinned Bicep build+lint step (v0.49.2).
- No Azure deployment, no subscription, no tenant touched. The demo doc
  (`docs/demonstrations/azure-validation.md`) labels the validation
  static.

### SOC Operations Dashboard

- `docs/demonstrations/dashboard-walkthrough.md` — live-verified
  2026-12-01: app started, KPIs 200 total / 124 open or investigating,
  severity filter, alert #1 detail + timeline, 404 for `/alerts/99999`.
- Screenshots are from the running Flask app and were verified not stale.
- **Limitation documented, not simulated:** no investigation-outcome
  function exists (no POST route, no form). The README lists it as
  future work. The walkthrough says so explicitly rather than showing a
  capability the app does not have.

### AI Cybersecurity Automation

- `docs/demonstrations/ai-soc-workflow.md` — live-verified 2026-12-01:
  one synthetic alert through validation, enrichment, analysis, the
  human review gate, action approval/rejection, audit log, and draft
  report.
- Evaluation results: injection 9/9, benign 3/3, malformed 4/4,
  0 failures.
- Honest architecture statements: the engine is deterministic rules;
  LocalProvider is a stub; ApiProvider is disabled by default
  (`generate` raises NotImplementedError); the human gate pauses by
  default; all 8 BLOCKED_ACTIONS are rejected even when approved.
- Coverage gaps documented: no test for invalid model output (no model
  output is consumed by design), `enrich()` external-failure branch
  untested, no PII-redaction feature.

### Python Security Automation (new this round)

- `docs/demonstrations/python-tools-demo.md` — setup, `bash
  scripts/run-samples.sh` (verified: "All six tools ran successfully."),
  `python -m pytest -q` (56 passed in 0.15s), and one tool run by hand,
  with verbatim expected output. Linked from the README §11.
- Limitation documented: IP reputation runs in local mode only (no
  external lookup; reputation always "unknown" for valid IPs).

### Incident Response and DFIR Lab (new this round)

- `docs/demonstrations/dfir-investigation-demo.md` — setup, Scenario 01
  timeline (13 events, verbatim first lines), full campaign timeline
  (102 events merged across six evidence files), `python -m pytest -q`
  (6 passed in 0.08s), and an IOC cross-check by hand. Linked from the
  README §12c.
- Limitation documented: only Scenario 01 has a full worked
  investigation report; Scenarios 02–08 have briefs and evidence but no
  completed final report yet.

## 4. Tests executed this round

Full results in [TEST_REPORT.md](TEST_REPORT.md). Summary (all re-run
2026-12-01, Python 3.12.3, pytest 9.2.0):

| Repo | Command | Result |
|---|---|---|
| SOC-Operations-and-Playbooks | `python -m pytest -q` | 7 passed in 0.03s |
| SIEM-Detection-Engineering | `python -m pytest -q` | 10 passed in 0.20s |
| Incident-Response-and-DFIR-Lab | `python -m pytest -q` | 6 passed in 0.08s |
| Python-Security-Automation | `python -m pytest -q` | 56 passed in 0.15s |
| Azure-Cloud-Security-Lab | `python -m pytest -q` | 8 passed in 0.03s |
| AI-Cybersecurity-Automation | `python -m pytest -q` | 38 passed in 0.05s |
| SOC-Operations-Dashboard | `python -m pytest -q` | 14 passed in 0.72s |
| **Total** | | **139 passed, 0 failed, 0 skipped** |

Scanners re-run this round: gitleaks 8.24.3 — 0 findings in all 9 repos;
pip-audit 2.10.1 — no known vulnerabilities in all 7 requirements files.
Earlier Dec 1 scans (Checkov, Bicep CLI, Terraform) are recorded in
TEST_REPORT.md with their versions and results.

## 5. Quality check (Phase 12)

- Central `tools/check_links.py`: all 7 linked repositories verified.
- Relative-link sweep over every Markdown file in all 9 repos (60
  links): 0 broken.
- CI badges point at real workflows, all green on `main`.
- One duplicate noted: `ROADMAP.md` exists both in the central repo
  (canonical, published) and at the local portfolio root
  (`~/workspace/cybersecurity-portfolio/ROADMAP.md`, stale — still says
  "Project 1 in development"). The root copy is a local working file, not
  published anywhere; it was left alone rather than deleted without
  instruction. If it is ever copied into a repo by mistake it would
  conflict with the canonical one — the central-repo copy is the source
  of truth.

## 6. Remaining issues (open)

| # | Issue | Status |
|---|---|---|
| R-1 | **Pin order decision.** The brief's Phase 6 recommends Python 3rd / AI 4th. The profile currently has AI 3rd / Python 4th (set Dec 1 ~11:24 PM per the master audit's order). Pins were NOT changed this round. Needs the user's word on which order to keep. | Awaiting user decision |
| R-2 | **SIEM brute-force / password-spraying rules** fire on a single 4625 while their text requires >10 in 5 min. Needs count aggregation + a burst dataset. | Follow-up |
| R-3 | **AI invalid-model-output test** — none exists; no model output is consumed by design, so the gap is documented rather than tested. If a real provider is ever wired in, this becomes a required test. | Documented |
| R-4 | **AI `enrich()` external-failure branch** untested; **no PII-redaction feature**. | Documented |
| R-5 | **Dashboard investigation-outcome function** does not exist (no POST route/form). Listed as future work in the README. | Planned |
| R-6 | **Azure customer-managed keys** (CKV2_AZURE_1) — future work; needs a Key Vault. Microsoft-managed keys are acceptable for synthetic lab data. | Planned |
| R-7 | **DFIR final reports for Scenarios 02–08** not yet written (Scenario 01 is the worked example). | Planned |
| R-8 | **No live deployments anywhere**: no Docker image built, no Azure deployment, no LogScale tenant execution, no live LLM provider. All validation is static or local. This is by design and disclosed in every README; it is not a defect to hide. | By design |
| R-9 | Stale local-only `ROADMAP.md` at the portfolio root (see §5). | Housekeeping |

## 7. Items needing user approval

1. **Merge** — nothing in this remediation has been pushed or merged.
   PRs are not yet created. Merging the `remediation-2026-12-01`
   branch requires the user's explicit approval per the brief's rules.
2. **Pin order** (R-1) — Python 3rd / AI 4th (brief) vs AI 3rd /
   Python 4th (current). A browser change needs the user's word.
3. **No deployment work** — no Azure subscription, tenant, or billable
   resource was used, and none is proposed without approval.
4. **No video or social post** was published from any demonstration.
