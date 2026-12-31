# Portfolio Audit — github.com/mizanurhtx

> Historical snapshot from December 1, 2026. For the current inventory and verification steps, see [Run and test the labs](VERIFY.md).

**Audit date:** 2026-12-01 (America/Chicago)
**Auditor:** Master audit, Stage 1–3 (inventory, source audit, baseline report)
**Scope:** All 9 public repositories owned by https://github.com/mizanurhtx
**Method:** Every repository was read end-to-end locally and verified against
GitHub via the API the same day. Test counts come from running the suites,
not from README claims. Workflow status comes from actual GitHub Actions
runs. No repository was classified "complete" without technical evidence.

Two corrections to the audit brief's repository list: the brief named
"Azure-Security-Engineering" — the actual repository is
**Azure-Cloud-Security-Lab**. The brief named
"SOC-Incident-Response-Playbooks" — the actual repository is
**SOC-Operations-and-Playbooks**. The inventory below uses the real names.

## 1. Repository inventory

Last push is shown in Central time; GitHub records it in UTC (pushes on
2026-12-02 04:38–04:47 UTC are 2026-12-01 22:38–22:47 CST). Commit counts
are from the GitHub API. "Tests" is the count measured by running the suite
on 2026-12-01 (see `TEST_REPORT.md`).

| Repository | Description | Language | Branch | Last push (CST) | Commits | README | LICENSE | .gitignore | Tests | Workflows | Maturity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Cybersecurity-Engineering-Portfolio](https://github.com/mizanurhtx/Cybersecurity-Engineering-Portfolio) | Central portfolio: 7 projects, Pages site, link checker | Python | main | 2026-12-01 22:38 | 7 | yes | yes | yes | — (link checker, no test suite) | ci.yml | Documentation only |
| [SOC-Operations-and-Playbooks](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks) | 12 SOC incident response playbooks, severity & escalation matrices, templates, synthetic cases. NIST SP 800-61 Rev. 3, MITRE ATT&CK | Python | main | 2026-12-01 22:39 | 5 | yes | yes | yes | 7 (pytest) | ci.yml, markdown-lint.yml | Functional but needs improvement |
| [SIEM-Detection-Engineering](https://github.com/mizanurhtx/SIEM-Detection-Engineering) | 15 validated Sigma rules, CrowdStrike LogScale queries, threat hunts, synthetic datasets, MITRE ATT&CK | Python | main | 2026-12-01 22:40 | 5 | yes | yes | yes | 10 (pytest) | ci.yml | Functional but needs improvement |
| [Incident-Response-and-DFIR-Lab](https://github.com/mizanurhtx/Incident-Response-and-DFIR-Lab) | 8 investigation scenarios with synthetic evidence, timelines, 1 full incident report | Python | main | 2026-12-01 22:41 | 5 | yes | yes | yes | 6 (pytest) | ci.yml | Functional but needs improvement |
| [Python-Security-Automation](https://github.com/mizanurhtx/Python-Security-Automation) | 6 defensive Python tools (stdlib only): file hashing, IOC extraction, log analysis, IP enrichment, reporting, file integrity | Python | main | 2026-12-01 22:41 | 5 | yes | yes | yes | 56 (pytest) | ci.yml | Complete and verified |
| [Azure-Cloud-Security-Lab](https://github.com/mizanurhtx/Azure-Cloud-Security-Lab) | Azure + Entra ID lab: landing zone, RBAC, MFA, Conditional Access, PIM, Defender for Cloud, Terraform, Bicep | Python | main | 2026-12-01 22:42 | 5 | yes | yes | yes | 8 (pytest) | ci.yml | Partially implemented |
| [AI-Cybersecurity-Automation](https://github.com/mizanurhtx/AI-Cybersecurity-Automation) | AI-assisted SOC automation, human-in-the-loop: alert summarisation, phishing analysis, TI enrichment, report generation. No autonomous containment | Python | main | 2026-12-01 22:43 | 5 | yes | yes | yes | 38 (pytest) | ci.yml | Functional but needs improvement |
| [SOC-Operations-Dashboard](https://github.com/mizanurhtx/SOC-Operations-Dashboard) | Flask alert-queue dashboard: KPIs, filters, alert detail, 200 synthetic alerts | Python | main | 2026-12-01 22:43 | 4 | yes | yes | yes | 14 (pytest) | ci.yml | Functional but needs improvement |
| [mizanurhtx](https://github.com/mizanurhtx/mizanurhtx) | GitHub profile README | — | main | 2026-12-01 22:47 | 13 | yes | no | yes | — | none | Documentation only |

**Totals:** 9 public repositories, 139 tests passing across the 7 project
repositories (7 + 10 + 6 + 56 + 8 + 38 + 14). Primary language is Python
in every code repository (GitHub's language detection; the docs repositories
are mostly Markdown with Python validator tooling). All repositories use
`main` as the default branch. Every repository has a README and a LICENSE
except the profile repository, which is a single README and needs no
license. Every repository has a `.gitignore`.

### Classification rationale

- **Python-Security-Automation — Complete and verified.** The only repo
  where every claimed behaviour was executed and measured: 56 tests pass,
  Ruff check and format clean, Bandit 0 issues, `scripts/run-samples.sh`
  runs all six tools successfully, no known vulnerabilities in pip-audit.
- **SOC playbooks, SIEM, DFIR, AI, Dashboard — Functional but needs
  improvement.** Each one runs, is tested, and has green CI, but each has a
  documented gap that keeps it from "complete": SOC Mermaid rendering on
  GitHub not visually confirmed; SIEM LogScale queries never executed
  against a real tenant; DFIR full reports exist only for Scenario 01; AI
  provider is a stub (local mode only); Dashboard Docker image never built
  and the app has no authentication (by design — synthetic data only).
- **Azure-Cloud-Security-Lab — Partially implemented.** Design
  documentation, 3 validated Policy JSONs, and Terraform `fmt` + `validate`
  passing are real, but the infrastructure was never applied and the Bicep
  templates were never built — no Azure CLI or subscription was available.
  The repo is honest about this; it is not a deployed lab.
- **Central portfolio, profile README — Documentation only.** No
  application code. The central repo's link-checker tool and Pages site are
  verified working, and the profile README's claims were verified against
  the repositories.

No repository is classified "Incomplete or broken" or "Experimental". No
repository is a stub.

## 2. Technical findings

Findings from this audit and the earlier same-day audit, after revalidation.
"Fixed" means fixed and verified on 2026-12-01; the evidence is in
`REMEDIATION_REPORT.md`.

### High

1. **Dashboard event-count bug (fixed).** `tools/generate_alerts.py`
   stored `event_count` as a separate random draw while the timeline held
   3–5 events; 193 of 200 alerts showed a count their own timeline
   contradicted (e.g. "Related events: 16" above 3 entries). Fixed so the
   count is derived from the events generated; a test now asserts the
   displayed count equals the timeline entries. Verified: 0 mismatches.
2. **Azure CIS Benchmark v2.0 section numbers systematically wrong
   (fixed).** ~35 mappings across 9 files pointed at the wrong chapters
   (identity → 6.x, networking → 3.x, logging → 8.x). Corrected against
   the published v2.0 structure (1 IAM, 2 Defender, 3 Storage, 5 Logging
   and Monitoring, 6 Networking, 7 VMs, 8 Key Vault).
3. **DFIR wrong Windows event ID (fixed).** Event 4697 (service install)
   was used for scheduled-task persistence in 9 files; the correct ID is
   4698. Evidence, scenario text, timeline builder, README, and SOURCES
   were all corrected; zero 4697 references remain.
4. **Python file-integrity tool crashed on re-baseline (fixed).**
   Re-running `baseline --out <same path>` raised an uncaught
   `PermissionError` (baseline is chmod 0o444), and the baseline's own
   output files were hashed into the next check, reporting phantom
   changes every run. Fixed with a writability restore and an `exclude`
   parameter; 3 new tests cover it (53 → 56 tests).
5. **SIEM rules overclaimed what their selections do (fixed).** 9 of 15
   rules had titles/descriptions the selection could not support (e.g.
   "impossible travel" for a single sign-in from a high-risk country;
   "large volume" exfiltration with no volume condition; brute-force
   limited to interactive logons). Retitled and corrected; one rule's
   log source and service name were also wrong (7045/7036 are System log
   events, not Security).

### Medium

6. **SOC playbook content holes (fixed).** All 12 playbooks §16 had only
   the authorisation rule and no incident-specific containment; §23 was an
   identical generic list in all 12. Both now have incident-specific
   content. §17/§18 contained 24 lines of literal Python list reprs,
   converted to Markdown bullets.
7. **AI module docs contradicted the code (fixed).** Module 1/2/3 worked
   examples quoted risk scores and field values the code does not return
   for the shown input (e.g. module 2 claimed 9, the code scores 10).
   Corrected to measured values, verified live.
8. **DFIR beaconing math impossible (fixed).** "48 connections in 60
   minutes, ~75-second interval, first seen 15:45, alert 16:20" cannot
   hold (35-minute window). Corrected to ~45s throughout, including the
   evidence CSV and the worked-exercise answer.
9. **SOC markdown-lint was failing on GitHub (fixed).** The
   `markdown-lint.yml` workflow failed on both runs before the fix
   (placeholder grep matched `TESTING.md`). Fixed with a
   `.markdownlint.json` and workflow correction; verified green after the
   push.
10. **CI did not run the test suites in three repos (fixed).** DFIR and
    Azure CI had no pytest step; SOC CI ran only the structure check.
    All three now run pytest in CI. SIEM CI installed dependencies from
    an unpinned inline `pip install`; it now installs from
    `requirements-dev.txt`.
11. **Dashboard Dockerfile promised a setup the app could not do
    (fixed).** The comment described mounting a volume at `/app/data` and
    setting `DB_PATH`, but the app never read `DB_PATH`. The app now reads
    it, and the Dockerfile documents a working `docker run` example. The
    image itself is still unbuilt (no Docker in the environment).

### Low

12. **Duplicate architecture file in the AI repo (fixed).**
    `architecture/architecture.md` was byte-identical to
    `docs/architecture.md`; the duplicate was removed.
13. **AI `.env` instructions were wrong (fixed).** README and
    `.env.example` told users to copy `.env.example` to `.env`, but no
    code loads `.env` (no python-dotenv; the provider reads
    `os.environ` only). Both now say to export the variables in the
    shell.
14. **Copy-pasted SECURITY.md/CONTRIBUTING.md in the dashboard (fixed).**
    They described a file-integrity tool and a `src/` layout that do not
    exist in the Flask app. Rewritten for the dashboard.
15. **Stale "not published / CI not run" claims (fixed).** Multiple
    READMEs and TESTING.md files still said the repositories were not
    published or CI had not executed, after publication. All corrected to
    the verified status.
16. **Central README was pre-publication text (fixed).** It said "six
    independent projects" and "READY FOR APPROVAL… Not published". Now
    seven projects, published status, dashboard node in the diagram.
17. **Python repo GitHub description still says "53 tests passing"
    (open).** Found during this inventory: the repository description on
    GitHub was not updated when the suite grew to 56. The README is
    correct (56); the description field is stale. Fix: edit the repo
    description on GitHub (or via API) to 56 tests.

## 3. Security findings

- **Secret scan: 0 findings.** gitleaks 8.24.3 scanned the working tree
  and local history of all 9 repositories; the GitHub secret-scanning API
  reports 0 open alerts on all 9 repositories. The only `.env` file is
  the AI repo's `.env.example` with an **empty** key value. No real IPs
  (only TEST-NET/documentation ranges), no third-party email addresses
  (only the user's own mrahmanhtx@gmail.com).
- **Dependency scan: clean.** pip-audit 2.10.1 found no known
  vulnerabilities in any requirements file or installed venv.
- **Dashboard has no authentication — by design, and stated.** The Flask
  app serves synthetic data only, has no login, session, or CSRF
  protection, and uses parameterized SQL. It must not be exposed publicly
  with real data; the README states this. Do not add auth theatre to a
  demo app — if it is ever deployed with real data, authentication is a
  prerequisite, not an enhancement.
- **AI repo human gate intact.** The orchestrator enforces a human
  approval gate; 8 actions are blocked from autonomous execution;
  injection resistance measured 9/9; the report generator now labels the
  raw alert description as untrusted data. No autonomous containment.
- **CI hardening applied this audit.** `permissions: contents: read`
  added to all 9 workflows; pip-audit steps added to the Python, AI, and
  Dashboard CI (blocking); all GitHub Actions already pinned to major
  versions (checkout@v4, setup-python@v5, setup-terraform@v3,
  markdownlint-cli2-action@v16); all floating dev pins now exact
  (pytest==9.2.0, ruff==0.17.6, bandit==1.9.4, pyyaml==6.0.4,
  setuptools==80.9.0).
- **Python code audit.** No hardcoded credentials, no unsafe
  deserialization, no command injection, no path traversal, no insecure
  HTTP. Tools are stdlib-only, local mode only, private IPs never sent
  externally.

## 4. Documentation findings

- **README structure.** All 7 project READMEs use a consistent
  18-section form covering the template's ground (title, overview,
  problem, objectives, architecture, stack, structure, install,
  configuration, run, usage, sample input/output, screenshots, testing,
  security, limitations, future improvements, references, license). No
  empty sections. No restructuring was done in this audit — the form is
  already consistent and the content is specific per repo.
- **AI tells.** No classic filler found in any repository's own docs
  (zero hits for "delve", "leverage", "Furthermore", "Moreover",
  "cutting-edge", "In today's digital landscape"). The real AI tells
  were factual, and they were the items fixed in §2.
- **Screenshots are genuine.** 19 real images in `docs/images/` in each
  repo: genuine Flask app screenshots, verbatim terminal output, Mermaid
  renders of diagrams already in the repos, and a DFIR timeline chart
  plotted from the merged 102 evidence events. Nothing AI-generated or
  mocked. All verified live (HTTP 200).
- **"10+ years" claim removed.** The profile, site, and presentation
  previously claimed "10+ years of IT and security experience", which
  conflicts with the 2026-11-24 resume on file (CB&I Cybersecurity
  Analyst Sep 2025–Present; US Bangla Junior Cybersecurity Analyst Jun
  2022–Aug 2024) and LinkedIn (4+ years). Per the user's decision the
  number was dropped; all three now say "IT and security experience".
  Verified live.
- **Test-count accuracy.** The profile said "200+ tests passing"; the
  measured total is 139. Corrected everywhere (profile, central README,
  site). The Python language bar was 100 blocks for 91.0%; corrected to
  91 blocks.
- **Stale claims fixed this audit.** See §2 items 15–16 and
  `REMEDIATION_REPORT.md` Issue A–D.

## 5. Testing findings

- **139 tests, all passing, verified by execution on 2026-12-01:**
  SOC 7, SIEM 10, DFIR 6, Azure 8, Python 56, AI 38, Dashboard 14.
  Full commands and results are in `TEST_REPORT.md`.
- **Validators all pass:** playbook checker 12/12, Sigma validator
  15/15, DFIR timeline builder 102 events, Azure policy validator 3/3,
  Terraform `fmt` + `validate` pass (1.9.8), AI evaluation 20/20 with 0
  processing failures.
- **Coverage gaps (honest, not hidden):** no test executes LogScale CQL
  (no tenant); no test applies Terraform or builds Bicep (no Azure CLI);
  no test builds the Docker image (no Docker); Mermaid rendering on
  GitHub not visually confirmed for SOC playbooks; DFIR full reports
  exist only for Scenario 01.
- **CI status:** all workflows green on the latest pushed heads at the
  time of this audit, including the previously failing SOC markdown-lint.
  The CI hardening changes made in this master audit (permissions,
  pip-audit steps, pytest steps, pinned deps) have not yet been pushed,
  so their CI runs are pending the next push — they are validated locally
  only. See `REMEDIATION_REPORT.md`.

## 6. Priority classification

| Priority | Item | Why |
|---|---|---|
| P0 — done | All §2 High findings | Factual errors a reviewer would catch; all fixed and verified |
| P1 | Push the master-audit changes and confirm CI green | CI hardening is unvalidated on GitHub until pushed |
| P1 | Fix the Python repo description ("53 tests") | Live metadata contradicts the README |
| P1 | Decide the 6 profile pins (Issue D) | Dashboard is the strongest demo and is currently unpinned |
| P2 | Build the dashboard Docker image | Closes the last "not verified" item in the dashboard README |
| P2 | DFIR full reports for scenarios 02–08 | Only Scenario 01 has one; the rest end with a summary |
| P2 | Validate Bicep templates (`az bicep build`) | Untested IaC in the Azure repo |
| P3 | Run LogScale CQL against a real tenant | Would turn illustrative queries into executed ones |
| P3 | Refresh profile language stats | Static 2026-12-01 snapshot; will drift |
| P3 | Visually confirm SOC Mermaid rendering on GitHub | Fences balanced and syntax reviewed; not yet seen rendered |

## 7. Recommended fixes

1. Push the working changes and verify every CI run on the new heads
   (see `REMEDIATION_REPORT.md` §5).
2. Edit the Python-Security-Automation GitHub description to 56 tests.
3. Choose the 6 pins per the preferred order in §8 below and apply them
   in the GitHub UI (pins cannot be changed via API).
4. Work the P2 items in `ROADMAP.md` order; do not add new projects
   before closing the known gaps in the existing seven.
5. Re-run the full test suites and re-scan for secrets after any future
   change; update the test totals in the profile and central README at
   the same time, from the measured run, not from memory.

## 8. Profile pinning — recommendation

Current pins (verified): SOC-Operations-and-Playbooks,
SIEM-Detection-Engineering, Incident-Response-and-DFIR-Lab,
Python-Security-Automation, Azure-Cloud-Security-Lab,
AI-Cybersecurity-Automation. The central portfolio repo and the dashboard
are unpinned.

Preferred order (technical evidence, strongest first):

1. **Cybersecurity-Engineering-Portfolio** — the landing page; every
   other repo is reached from it.
2. **SIEM-Detection-Engineering** — 15 validated Sigma rules, hunts,
   coverage matrix; the strongest detection-engineering evidence.
3. **AI-Cybersecurity-Automation** — 38 tests, 20/20 evaluation,
   injection resistance 9/9, human gate; the most distinctive project.
4. **Python-Security-Automation** — the only repo classified Complete
   and verified; 56 tests, Ruff/Bandit clean.
5. **SOC-Operations-Dashboard** — the only project with a runnable UI
   and real screenshots; the best demo.
6. **Incident-Response-and-DFIR-Lab** — 8 scenarios, 102 merged events,
   timeline builder; edges out Azure because the evidence and tooling
   are executed, not just designed.

Azure-Cloud-Security-Lab drops out of the six because its infrastructure
was never applied — honest, but weaker evidence than the six above. Pins
cannot be changed via API; apply them in the GitHub UI (profile →
"Customize your pins") or in a browser session. Do not claim they were
changed unless verified.
