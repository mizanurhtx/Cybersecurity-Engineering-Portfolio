# Remediation Report — Portfolio Audit 2026-12-01

> Historical snapshot from December 1, 2026. For the current inventory and verification steps, see [Run and test the labs](VERIFY.md).

**Date:** 2026-12-01 (America/Chicago)
**Scope:** All 9 public repositories at https://github.com/mizanurhtx
**Status of the changes in this report:** Local files only. Nothing has
been pushed or merged as part of this master audit. The earlier same-day
audit's fixes were pushed and verified (all CI green, images live).

Two audit rounds happened on 2026-12-01. Round 1 was the full-profile
"does it look AI generated?" audit; Round 2 is this master audit. Both are
covered here. Issues are grouped by round, then by repository.

## 1. Issues identified — Round 1 (full-profile audit)

| # | Repository | Issue | Severity |
|---|---|---|---|
| R1-1 | Dashboard | `event_count` contradicted the timeline in 193/200 alerts | High |
| R1-2 | Dashboard | Dockerfile promised a `DB_PATH` volume setup the app ignored | Medium |
| R1-3 | Dashboard | SECURITY.md/CONTRIBUTING.md copy-pasted from another repo | Medium |
| R1-4 | DFIR | Event 4697 used for scheduled tasks (correct: 4698), 9 files | High |
| R1-5 | DFIR | Beaconing math impossible (75s interval in a 35-min window) | Medium |
| R1-6 | DFIR | Scenario timeline ranges did not match the evidence rows | Medium |
| R1-7 | DFIR | "40 minutes" office-to-attacker sign-in gap (actual ~51 min) | Low |
| R1-8 | Azure | CIS Benchmark v2.0 section numbers systematically wrong (~35 mappings) | High |
| R1-9 | Azure | Terraform status contradicted TESTING.md (claimed unvalidated) | Medium |
| R1-10 | Azure | PowerShell checklist missing Az.Storage/Az.Network modules; promised a Defender score check that does not exist | Medium |
| R1-11 | Python | Re-baseline over the same path crashed (`PermissionError`) | High |
| R1-12 | Python | Baseline output files hashed into the next check (phantom changes) | High |
| R1-13 | Python | `ruff format --check` failed on 8 files while "Ruff clean" was claimed | Medium |
| R1-14 | AI | Module 1/2/3 doc examples contradicted the code's measured output | Medium |
| R1-15 | AI | Duplicate architecture file (byte-identical) | Low |
| R1-16 | AI | `.env` instructions described a setup the code does not support | Medium |
| R1-17 | SOC | Playbooks had no incident-specific containment (§16) or recommendations (§23) | Medium |
| R1-18 | SOC | markdown-lint workflow failing on GitHub (both runs) | Medium |
| R1-19 | SIEM | 9 of 15 rules overclaimed what their selections do | High |
| R1-20 | SIEM | Coverage count wrong (13 techniques / 8 tactics; actual 14 / 9) | Low |
| R1-21 | Profile | "200+ tests passing" — measured total is 139 | Medium |
| R1-22 | Profile | Python language bar 100 blocks for 91.0% | Low |
| R1-23 | Profile/site/central | "10+ years of IT and security experience" vs resume (CB&I Sep 2025–Present; US Bangla Jun 2022–Aug 2024) and LinkedIn (4+ years) | High (credibility) |
| R1-24 | Central | README still pre-publication ("six projects", "Not published") | Medium |
| R1-25 | Central | Site said "7 repositories"; the account has 9 | Low |

## 2. Issues fixed — Round 1

| # | Change | Files | Technical reason | Validation |
|---|---|---|---|---|
| R1-1 | `event_count` now derived from the events generated; test asserts displayed count equals timeline entries | `SOC-Operations-Dashboard/tools/generate_alerts.py`, `tests/test_dashboard.py`, `TESTING.md` | A stored count from a separate random draw could not match the timeline; the count must be a property of the events, not an independent value | Generator run twice → byte-identical DBs; mismatches 0 (was 193); pytest 14 passed; live check Alert #1 shows 4 with 4 entries |
| R1-2 | `create_app()` reads `DB_PATH` from the environment; `ensure_db()` creates the parent directory; Dockerfile comment corrected with a working `docker run` example; unused `ENV FLASK_APP` removed | `SOC-Operations-Dashboard/app.py`, `Dockerfile` | The documented volume mount was a no-op — the DB would silently live at `/app/alerts.db` | Live server: `/`, `/alerts`, filters, `/alerts/1` all 200; `/alerts/99999` 404 |
| R1-3 | SECURITY.md/CONTRIBUTING.md rewritten for the Flask app (no auth, parameterized SQL, pinned deps, synthetic data) | `SOC-Operations-Dashboard/SECURITY.md`, `CONTRIBUTING.md` | The old files described a file-integrity tool and a `src/` layout that do not exist in this repo | Read back; no references to nonexistent tools remain |
| R1-4 | 4697 → 4698, `service_name` → `task_name`; timeline builder reads `task_name` | `Incident-Response-and-DFIR-Lab/evidence/windows-events.jsonl`, `tools/timeline_builder.py`, 8 scenario files, README, SOURCES.md, lab-setup files | 4697 is service installation; scheduled-task creation is 4698. The `.job` record already said scheduled task, so the evidence contradicted itself | grep: zero `4697` remain; pytest 6 passed; timeline total still 102 events |
| R1-5 | Beacon interval corrected to ~45s in evidence, scenarios, timeline analysis, worked-exercise answer | `Incident-Response-and-DFIR-Lab/evidence/network-connections.csv`, `scenarios/05-*.md`, `timelines/timeline-analysis.md` | 47 gaps × 75s ≈ 59 min cannot fit a 35-min window; 47 gaps over 2090s ≈ 44.5s | Evidence re-parsed (CSV/JSONL all parse); pytest 6 passed |
| R1-6 | Scenario §4 timeline ranges corrected to the actual rows in each `timeline.csv` (8 scenarios) | All 8 `Incident-Response-and-DFIR-Lab/scenarios/*.md` | Ranges cited narrative end times, not the data | Verified against each `timeline.csv` |
| R1-7 | "40 minutes" → "~50 min" (08:14 → 09:05 is ~51 min) | `scenarios/01-*.md`, `investigation-reports/IR-2026-11-30-001-*.md` | Arithmetic | Read back; containment-time claims (09:05 → 09:45) checked and left alone |
| R1-8 | ~35 CIS mappings corrected to the published v2.0 structure | `Azure-Cloud-Security-Lab/architecture/*.md`, `identity/*.md`, `policies/policy-design.md`, `monitoring/diagnostic-logging.md`, `assessments/*.md` | Identity → 1.x, Defender → 2.x, Storage → 3.x, Logging → 5.x, Networking → 6.x; the repo had them rotated | Grep sweeps: zero wrong CIS refs remain; storage 3.1/3.2 and RDP/SSH 6.1–6.2 verified correct |
| R1-9 | Terraform header and README rewritten: validated 2026-12-01 with Terraform 1.9.8, never applied; "pinned" corrected to "version constraints" | `Azure-Cloud-Security-Lab/terraform/main.tf`, `terraform/README.md`, `TESTING.md` | Status text contradicted TESTING.md; `~> 4.0` and `required_version` are ranges, not pins | pytest 8 passed; policy validator 3/3 |
| R1-10 | Added Az.Storage and Az.Network to `#Requires`; removed the Defender secure-score bullet the script does not implement | `Azure-Cloud-Security-Lab/powershell/Get-AzSecurityPosture-Checklist.ps1` | The script calls `Get-AzStorageAccount` and `Get-AzNetworkSecurityGroup`, which need those modules; the synopsis promised a check that does not exist | Read back |
| R1-11 | `save_baseline` restores writability (chmod 0o644, best-effort) before overwriting | `Python-Security-Automation/src/security_tools/file_integrity.py` | The first run chmods the baseline 0o444; a rewrite without restoring writability crashes for the file owner | Reproduced as user `nobody` before the fix; after the fix, create then re-create the same baseline exits 0 both times |
| R1-12 | New `exclude` parameter on `create_baseline`/`compare`; `main` passes the out path + digest path for both `baseline` and `check` | `Python-Security-Automation/src/security_tools/file_integrity.py` | A baseline stored inside the scanned directory was hashed into the next baseline and reported as added/modified on every check | Check now reports Added 0, Modified 0, Deleted 0, Unchanged 3 |
| R1-13 | Ran `ruff format`; format check now clean on all 10 files | 8 files under `Python-Security-Automation/src/` and `tests/` | CI only ran `ruff check`, so the "Ruff clean" claim was half true | `ruff check`: clean; `ruff format --check`: 10 files formatted |
| R1-14 | Doc examples corrected to measured values (module 1: medium/5/0.7; module 2: score 10; module 3: TEST-NET `is_private=True`) | `AI-Cybersecurity-Automation/modules/module-1/2/3-*.md`, `src/ai_soc/alert_summarizer.py` docstring | The docs quoted numbers the code does not return for the shown input | Re-run against the code live; all three examples now match exactly; evaluation re-run 20/20, report unchanged |
| R1-15 | Deleted the duplicate and its empty directory; README references only `docs/architecture.md` | `AI-Cybersecurity-Automation/architecture/architecture.md` | Byte-identical duplicate (2,095 bytes each) | grep: no other file referenced it |
| R1-16 | README and `.env.example` now say to export the variables in the shell and note `.env` is not read | `AI-Cybersecurity-Automation/README.md`, `.env.example` | No code loads `.env` (no python-dotenv; provider reads `os.environ` only) | Read back |
| R1-17 | 4 concrete containment steps and 2 incident-specific recommendations added per playbook; §17/§18 Python list reprs converted to Markdown bullets | `SOC-Operations-and-Playbooks/playbooks/*.md` (all 12) | A playbook section that only states the authorisation rule tells the analyst nothing incident-specific | `playbook_check.py` 12/12; structure check 12/12 with 24 sections |
| R1-18 | Added `.markdownlint.json` (MD013/MD060 off); fixed the workflow placeholder grep to exclude TESTING.md; fixed blank lines, bare URLs, one bare fence | `SOC-Operations-and-Playbooks/.markdownlint.json`, `.github/workflows/markdown-lint.yml`, README, TESTING.md | The workflow failed on both GitHub runs; tables/URLs do not fit an 80-column limit | markdownlint 0 issues in 30 files locally; verified green on GitHub after the push |
| R1-19 | 9 rules retitled/corrected to match their selections (log source, service name, aggregation, port list, FP lines); all 15 rules now link the specific ATT&CK technique page | `SIEM-Detection-Engineering/rules/*.yml`, `coverage-matrix.md`, `mitre-coverage.md` | A rule titled "impossible travel" that matches one sign-in is a false claim a detection engineer would catch immediately | `sigma_validate.py` 15/15; `test_detections.py` all PASS with unchanged match counts (auth 16, PowerShell 6, DNS 6, process 3, cloud MFA failures 4, unusual-country sign-ins 7) |
| R1-20 | Coverage corrected to 14 techniques (12 base) across 9 tactics | `SIEM-Detection-Engineering/mitre-coverage.md`, README | Counted from the rules, not from the old text | Verified against the rule set |
| R1-21 | "200+ tests" → 139 total everywhere (profile, central README, site) | `profile-README/README.md`, `Cybersecurity-Engineering-Portfolio/README.md`, `docs/index.html` | Measured total is 7+10+6+8+56+38+14 = 139; "200+" was invented | Verified live on the profile and site |
| R1-22 | Python bar trimmed from 100 blocks to 91 blocks | `profile-README/README.md` | Bar length must equal the percentage it labels (91.0%) | Read back: 91 blocks |
| R1-23 | Number removed per the user's decision: "Cybersecurity professional with IT and security experience" | `profile-README/README.md`, `Cybersecurity-Engineering-Portfolio/docs/index.html`, `PORTFOLIO-PRESENTATION.md` | The claim conflicted with the 2026-11-24 resume and LinkedIn (4+ years); the user chose to drop the number rather than change it to 4+ or keep 10+ | Verified live on the profile and the site |
| R1-24 | Central README rewritten to seven projects, published status, Project 7 summary, dashboard node in the diagram, complete structure listing | `Cybersecurity-Engineering-Portfolio/README.md` | The header and status block described a pre-publication portfolio | `check_links.py` all 7 verified, exit 0; Pages build success |
| R1-25 | Site hero/intro corrected to "9 public repositories" | `Cybersecurity-Engineering-Portfolio/docs/index.html` | The account has 9 public repos (7 projects + central + profile) | Verified via API; verified live on the site |

Also fixed in Round 1: 19 real images added (`docs/images/` in each
repo) — genuine Flask app screenshots, verbatim terminal output, Mermaid
renders, DFIR timeline chart from the merged 102 events. All pushed, all
CI green, all images verified live (HTTP 200). Render pipeline:
Playwright + Chromium headless shell + mermaid 11
(`~/workspace/.render/shot.mjs`).

## 3. Issues identified — Round 2 (this master audit)

| # | Issue | Finding | Severity |
|---|---|---|---|
| R2-A | Inconsistent Python test counts (53 vs 56) | Live READMEs already said 56; only local working documents (PROJECT-TRACKER.md, central README draft text) still said 53. No README was wrong. Corrected the local documents. | Low |
| R2-B | Reported GitHub Actions date of December 2, 2026 | Timezone artifact, not an error in the runs: CI runs happened 2026-12-02 00:03 UTC = 2026-12-01 18:03 CST. All 16 mentions across the portfolio reworded to "2026-12-01 CST" with a UTC note where the run timestamp is quoted. | Low |
| R2-C | Missing ROADMAP.md reference | The central README referenced `ROADMAP.md` (portfolio root) but the file existed only locally and was stale ("Project 1 in development; Projects 2–6 in planning"). The real `ROADMAP.md` is created in the central repository by this audit. | Medium |
| R2-D | Central portfolio repository not pinned | Current pins: SOC, SIEM, DFIR, Python, Azure, AI. The central repo and the dashboard are unpinned. Preferred order is in `PORTFOLIO_AUDIT.md` §8. Pins cannot be changed via API — this needs the user in the GitHub UI. Not changed. | Medium |
| R2-E | CI workflows lacked least-privilege permissions | No workflow set `permissions:`; the default token permissions applied. Added `permissions: contents: read` to all 9 workflows. | Medium |
| R2-F | CI did not run pytest in DFIR, Azure, SOC | DFIR and Azure CI had no pytest step; SOC CI ran only the structure check. Added pytest steps (DFIR 6, Azure 8, SOC 7). SIEM CI installed deps from an unpinned inline `pip install`; now installs from `requirements-dev.txt`. | Medium |
| R2-G | No dependency vulnerability scanning in CI | Added pip-audit steps (blocking) to Python, AI, and Dashboard CI. Local pip-audit 2.10.1 run is clean on all three. | Medium |
| R2-H | Floating development pins | pytest, ruff, bandit, pyyaml, setuptools were unpinned or ranged in dev requirements. Now exact: pytest==9.2.0, ruff==0.17.6, bandit==1.9.4, pyyaml==6.0.4, setuptools==80.9.0. | Low |
| R2-I | Python CI did not check formatting | Added `ruff format --check` to the Python CI workflow. | Low |
| R2-J | Central and profile repos had no `.gitignore` | Minimal `.gitignore` added to both (covers `.venv`, `__pycache__`, `*.pyc`, `*.db`). | Low |
| R2-K | Python repo GitHub description still says "53 tests passing" | Found during inventory (API read of repo metadata). The README is correct (56); the description field is stale. Not fixed in this round — fixing repo metadata is outside the document-writing scope of this task. | Low |

## 4. Issues fixed — Round 2

All of R2-A, R2-B, R2-C, R2-E, R2-F, R2-G, R2-H, R2-I, R2-J are fixed
locally. Validation: every affected test suite re-run locally (see
`TEST_REPORT.md`); workflow YAML read back for syntax; pip-audit clean.
The CI-side changes (permissions, pytest steps, pip-audit steps) are
validated locally only — their GitHub Actions runs are pending the next
push, because this audit makes no pushes without approval.

## 5. Remaining issues

1. **R2-K** — Python repo description ("53 tests") is stale on GitHub.
2. **Dashboard Docker image never built** — no Docker in the environment.
   The Dockerfile and `DB_PATH` handling are fixed and documented; the
   build itself is still untested.
3. **Bicep templates never executed** — no Azure CLI in the environment.
4. **LogScale CQL never executed against a real tenant** — queries are
   labelled illustrative; no tenant available.
5. **Mermaid rendering on GitHub not visually confirmed** for the SOC
   playbooks (fences balanced, syntax reviewed).
6. **DFIR full incident reports exist only for Scenario 01** — scenarios
   02–08 end with a summary section.
7. **Profile language stats are a static 2026-12-01 snapshot** — they
   will drift as code is added.
8. **Central README line 17** referenced `ROADMAP.md` (portfolio root)
   while the file lived only locally — fixed by this audit: the reference
   is now a working relative link and the file exists in the central
   repository.
9. **Local git working tree is not the source of truth.** The publish
   helper pushes via the GitHub API, so local `git status` shows
   uncommitted changes on `main` that are already live on GitHub. No
   dedicated working branch was created for this document-writing task;
   the master brief's branch rule is recorded here as not applied to
   these four documents, which are local-only until approved.

## 6. Items requiring user approval

1. **Pushing any of this audit's changes.** No push has been made in
   this round. Approval is needed before the CI hardening, README fixes,
   and the four new documents go live.
2. **Merging / publishing.** There is no pull request; changes are local
   files. The user should say explicitly whether to push to `main`
   (the repositories have no branch protection requiring a PR).
3. **Profile pins (Issue D).** Pins cannot be changed via API. Apply the
   preferred order in `PORTFOLIO_AUDIT.md` §8 in the GitHub UI
   (profile → "Customize your pins"), or approve a browser session to do
   it. Do not treat the pins as changed until verified on the live
   profile.
4. **Fixing the Python repo description (R2-K).** One-line metadata edit
   on GitHub; needs either API access or a browser session.
5. **Any future work that touches a real Azure subscription, a LogScale
   tenant, or Docker Hub.** None was done and none is proposed without
   explicit approval.
