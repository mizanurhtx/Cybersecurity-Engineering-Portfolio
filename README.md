# Cybersecurity Engineering Portfolio

A professional portfolio of seven independent, practical cybersecurity engineering
projects — SOC operations, detection engineering, incident response and forensics,
Python security automation, Azure cloud security, AI-assisted SOC automation,
and a SOC operations dashboard.

**Owner:** Mizanur Rahman — Cybersecurity professional
**Certifications:** CompTIA Security+ · CEH · CCNA
**Status:** All 7 projects + central portfolio published on GitHub under
[mizanurhtx](https://github.com/mizanurhtx) (2026-12-01), with CI passing on
every project repository.

> **A note on honesty.** Every project states plainly what it is: what was implemented
> and tested, what is documentation only, what is simulated with synthetic data, and
> what is planned. Nothing here claims production use, live-environment testing, or
> results that were not measured. See [ROADMAP.md](ROADMAP.md) and each project's
> `TESTING.md` for the classification of every feature.

## Projects at a Glance

| # | Project | Repository | Focus | Status |
|---|---|---|---|---|
| 1 | SOC Operations and Incident Response Playbooks | [SOC-Operations-and-Playbooks](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks) | 12 incident response playbooks, templates, severity & escalation matrices | Published — CI + playbook validator, 7 tests |
| 2 | SIEM Detection Engineering and Threat Hunting | [SIEM-Detection-Engineering](https://github.com/mizanurhtx/SIEM-Detection-Engineering) | Sigma rules, CrowdStrike LogScale queries, threat hunts, synthetic test data | Published — CI + Sigma validator, 10 tests |
| 3 | Incident Response and Digital Forensics Lab | [Incident-Response-and-DFIR-Lab](https://github.com/mizanurhtx/Incident-Response-and-DFIR-Lab) | 8 investigation scenarios with synthetic evidence and timelines | Published — CI + timeline builder, 6 tests |
| 4 | Python Security Automation | [Python-Security-Automation](https://github.com/mizanurhtx/Python-Security-Automation) | 6 defensive Python tools, pytest suite, CI | Published — 56 tests, Ruff & Bandit clean |
| 5 | Azure and Entra ID Cloud Security Lab | [Azure-Cloud-Security-Lab](https://github.com/mizanurhtx/Azure-Cloud-Security-Lab) | Landing-zone design, identity security, IaC, policy | Published — CI + policy validator, 8 tests |
| 6 | AI Cybersecurity and SOC Automation | [AI-Cybersecurity-Automation](https://github.com/mizanurhtx/AI-Cybersecurity-Automation) | Alert summarisation, phishing analysis, enrichment, human-in-the-loop orchestration | Published — 38 tests, evaluation 20/20 |
| 7 | SOC Operations Dashboard | [SOC-Operations-Dashboard](https://github.com/mizanurhtx/SOC-Operations-Dashboard) | Flask alert-queue dashboard: KPIs, filters, alert detail, 200 synthetic alerts | Published — 14 tests, CI |

All seven projects are live on GitHub under [mizanurhtx](https://github.com/mizanurhtx).
Local copies live in this workspace under the sibling project folders.

## Architecture

The seven projects are conceptually connected but independently usable. A detection
from Project 2 can trigger a playbook from Project 1; a scenario from Project 3
can be investigated with the tools from Project 4; the AI modules in Project 6
assist — never replace — the analyst workflow defined in Project 1; and Project 7
gives that workflow a queue to work from.

```mermaid
flowchart TD
    A[Telemetry: EDR, email gateway, IdP, firewall, DNS] --> B[Project 2: Detection Engineering]
    B --> C{Alert triaged}
    C -->|Incident| D[Project 1: SOC Playbooks]
    C -->|Hunt| E[Project 2: Threat Hunts]
    D --> F[Project 3: IR & DFIR Lab scenarios]
    D --> G[Project 4: Python automation tools]
    D --> H[Project 6: AI-assisted analysis]
    H --> I[Human analyst review & approval]
    I --> D
    D --> K[Project 7: SOC Dashboard queue]
    K --> D
    J[Project 5: Azure & Entra ID security] --> A
    J --> D
```

![How the seven projects connect](docs/images/portfolio-map.png)

*Rendered from the Mermaid diagram above — telemetry flows through detection, triage, playbooks, and the dashboard queue, with the Azure lab feeding telemetry and the AI modules assisting the analyst.*

## Project Summaries

### Project 1 — SOC Operations and Incident Response Playbooks

Twelve detailed, operationally realistic playbooks covering phishing, business email
compromise, malware, ransomware, suspicious PowerShell, brute force, account
compromise, privilege escalation, suspicious outbound traffic, exploited
vulnerabilities, suspicious DNS, and data exfiltration. Each playbook follows a
24-section structure aligned to NIST SP 800-61 Rev. 3, with MITRE ATT&CK mappings,
severity classification, decision trees, and evidence-preservation guidance, plus
incident templates, a severity matrix, an escalation matrix, and three synthetic
sample cases.

### Project 2 — SIEM Detection Engineering and Threat Hunting

Reusable, documented detections in Sigma, CrowdStrike LogScale (CQL — only where
syntax is verifiable against public documentation), and generic SIEM form, across
15 detection categories, with threat-hunting hypotheses mapped to MITRE ATT&CK,
synthetic logs, and automated tests for positive, negative, and malformed cases.

### Project 3 — Incident Response and Digital Forensics Lab

An isolated, repeatable lab with eight realistic scenarios — phishing to credential
compromise, endpoint malware, PowerShell abuse, simulated ransomware, suspicious
outbound connections, privilege escalation, cloud sign-in abuse, and exfiltration —
each with synthetic evidence, timelines, root-cause analysis, and a final report.

### Project 4 — Python Security Automation

Six defensive Python tools: file-hash calculator, IOC extractor, log analyser,
IP-reputation enrichment (local mode, no API key required), security report
generator, and file-integrity monitoring. Standard library first, pytest, Ruff,
Bandit, and GitHub Actions CI. Windows-compatible with PowerShell instructions.

### Project 5 — Azure and Entra ID Cloud Security Lab

Secure Azure landing-zone design, Entra ID identity architecture, least-privilege
RBAC, MFA and Conditional Access design, Privileged Identity Management, Defender
for Cloud monitoring, network segmentation, and Infrastructure as Code
(Terraform/Bicep/Azure Policy) with secure defaults — designed to be usable without
an enterprise tenant and without deploying paid resources.

### Project 6 — AI Cybersecurity and SOC Automation

Practical AI-assisted SOC workflows — alert summarisation, phishing analysis, threat
intelligence enrichment, incident-report generation, investigation assistance, and a
controlled orchestration workflow — with JSON schema validation, prompt templates,
audit logging, prompt-injection defences, and a documented human-in-the-loop
approval model. No autonomous destructive actions, ever.

### Project 7 — SOC Operations Dashboard

A working Flask web app for the alert queue: an overview with KPIs and
server-side SVG charts, a filterable alerts table, and a detail page per alert
with an event timeline. SQLite storage seeded by a deterministic generator
(200 synthetic alerts across 14 days, real MITRE ATT&CK technique IDs),
14 pytest tests, and GitHub Actions CI. The Docker image is defined but not
yet built — stated in the project's TESTING.md, not hidden.

![SOC Operations Dashboard overview](docs/images/alert-queue.png)

*The live dashboard overview: 200 synthetic alerts, KPIs, severity breakdown, and top MITRE ATT&CK techniques. Screenshot of the running Flask app.*

## Skills Demonstrated

- SOC operations, triage, and incident response (NIST SP 800-61 Rev. 3)
- Detection engineering: Sigma, LogScale/CQL, MITRE ATT&CK mapping
- Endpoint protection: CrowdStrike Falcon, Microsoft Defender
- Identity & cloud security: Microsoft Entra ID, Azure, Defender for Cloud
- Vulnerability management: Tenable
- Email & network security: Proofpoint, Cisco Umbrella, Palo Alto Networks
- Python security automation, testing, and CI
- AI-assisted security workflows with human oversight

## Repository Structure

```
Cybersecurity-Engineering-Portfolio/
├── README.md          # this file
├── LICENSE            # MIT
├── SECURITY.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── SOURCES.md         # authoritative references with verification dates
├── docs/              # GitHub Pages site (index.html, styles.css)
├── tools/
│   └── check_links.py # verifies every repo link in README.md
└── .github/workflows/ci.yml   # link checker, runs on every push
```

Each project repository follows the same conventions, adapted to its content.

## How to Use This Portfolio

- **Recruiters / hiring managers:** start with the project summaries above, then open
  Project 1 — it is the most complete today and shows the working standard.
- **Engineers:** each repository is self-contained; clone one and follow its README.
- **Reproducibility:** everything runs on free tools with synthetic data. No licences,
  tenants, or paid services are required to read, review, or run the local tooling.

## Testing and Status

Each project carries a `TESTING.md` stating what was checked and classifying every
feature as *implemented and tested*, *implemented but not fully tested*,
*documentation only*, *simulated*, *planned*, or *blocked*. Project 1's playbooks
are **documentation only** (reviewed, not exercised in a live incident) — that is
stated in each playbook, not hidden.

## Demonstrations and Audit Documents

Every project has a reproducible demonstration with synthetic data —
see [DEMONSTRATION_INDEX.md](DEMONSTRATION_INDEX.md) for the full list
with run commands. Audit documents for the 2026-12-01 targeted
remediation (branch `remediation-2026-12-01`): the
[remediation report](PORTFOLIO_REMEDIATION_REPORT.md) (findings,
fixes, remaining issues), the [test report](TEST_REPORT.md) (139 tests
passing, scanner results, limitations), and the
[change summary](CHANGE_SUMMARY.md) (per-repo changes; PRs not yet
created). The master audit is in [PORTFOLIO_AUDIT.md](PORTFOLIO_AUDIT.md),
and the roadmap is in [ROADMAP.md](ROADMAP.md).

## Security

See [SECURITY.md](SECURITY.md). No secrets, credentials, real personal data, or
employer information are included anywhere in this portfolio. All logs, accounts,
hosts, and indicators are synthetic.

## License

MIT — see [LICENSE](LICENSE).

## References

See [SOURCES.md](SOURCES.md) for the authoritative sources behind this portfolio,
each with publisher, URL, relevant section, and verification date (2026-12-01).
