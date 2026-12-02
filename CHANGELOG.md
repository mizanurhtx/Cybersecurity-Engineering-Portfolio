# Changelog

All notable changes to this repository are documented here. Dates are in
`YYYY-MM-DD` format.

## [1.3.0] — 2026-12-01

Targeted remediation (branch `remediation-2026-12-01`, not merged).

### Added

- `PORTFOLIO_REMEDIATION_REPORT.md` — findings rechecked with verdicts,
  fixes, evidence, remaining issues (pin-order decision, SIEM
  brute-force rule fix, AI coverage gaps, dashboard outcome function,
  Azure customer-managed keys), and items needing user approval.
- `TEST_REPORT.md` (overwrites the master-audit version) — all 7 suites
  re-run this round: 139 passed, 0 failed, 0 skipped; gitleaks 8.24.3
  and pip-audit 2.10.1 re-run clean; Checkov / Bicep / Terraform /
  Sigma results; limitations.
- `DEMONSTRATION_INDEX.md` — every demonstration, screenshot set,
  sample dataset, and demo script in the portfolio, with run commands
  and known gaps.
- `CHANGE_SUMMARY.md` — per-repo change list for this remediation
  (branch, files, reason, tests; PR links TBD — not created yet).

### Changed

- README: new "Demonstrations and Audit Documents" section linking the
  four reports above.

## [1.2.0] — 2026-12-01

### Added

- Master audit deliverables in this repository: `PORTFOLIO_AUDIT.md`
  (inventory of all 9 public repos, findings, pinning recommendation),
  `REMEDIATION_REPORT.md` (issues from both 2026-12-01 audit rounds,
  fixes, validation, remaining issues), `ROADMAP.md` (realistic roadmap,
  Priority 1: SIEM / Python / DFIR / Dashboard; Priority 2: AI / Azure /
  SOC playbooks), `TEST_REPORT.md` (139 tests passing, environment,
  security scans, limitations).
- CI hardening: `permissions: contents: read` on all 9 workflows;
  pytest steps added to DFIR, Azure, and SOC CI; SIEM CI now installs
  from `requirements-dev.txt`; `ruff format --check` in Python CI;
  pip-audit steps (blocking) in Python, AI, and Dashboard CI.
- Minimal `.gitignore` for the central and profile repositories.

### Changed

- Dev pins made exact across the portfolio: pytest==9.2.0,
  ruff==0.17.6, bandit==1.9.4, pyyaml==6.0.4, setuptools==80.9.0.
- All "2026-12-02" CI date mentions reworded to 2026-12-01 CST (the
  runs happened 2026-12-02 00:03 UTC = 2026-12-01 18:03 CST).
- README ROADMAP reference is now a working relative link to
  `ROADMAP.md` in this repository.

### Fixed

- Stale "53 tests" references in local working documents (live READMEs
  already said 56).

## [1.1.0] — 2026-12-01

### Added

- Project 7 (SOC Operations Dashboard) — Flask alert-queue app, 14 tests,
  published on GitHub.
- GitHub Actions CI workflow (`tools/check_links.py`) verifying every repo
  link in the README; CI badge status across all project repositories.
- GitHub Pages site in `docs/` (plain HTML/CSS, no build step).
- Runnable validator tools in the four documentation projects (playbook
  checker, Sigma validator, timeline builder, policy validator).

### Changed

- README now lists all seven projects with published status; the
  architecture diagram includes the dashboard.
- SOURCES.md covers all seven projects.

## [1.0.0] — 2026-12-01

### Added

- Initial central portfolio repository: overview of all seven projects, architecture
  diagram, project summaries, skills, and honest status reporting.
- Foundation documents: `PROJECT-TRACKER.md` at the portfolio root.
  (`ROADMAP.md` now lives in this repository — see [1.2.0].)
- Project 1 (SOC Operations and Incident Response Playbooks) completed locally —
  see that repository's `CHANGELOG.md`.
