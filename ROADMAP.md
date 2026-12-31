# Portfolio Roadmap

The [portfolio index](README.md) lists nine independent projects. The milestones below address gaps in validation or documentation. Each project’s testing notes and GitHub Actions runs record the evidence for that repository.

| Project | Current scope | Next milestone |
|---|---|---|
| [The Missing Alert](https://github.com/mizanurhtx/The-Missing-Alert) | Replay cases with expected outcomes and optional SIEM observations. | Validate the comparison workflow with a redacted export from an authorized lab. |
| [SOC Automation and SOAR](https://github.com/mizanurhtx/Enterprise-SOC-Automation-SOAR) | Local FastAPI and SQLite reference implementation with synthetic alerts, case correlation, audit records, and simulated response decisions. | Add synthetic regression coverage for events that straddle a UTC hour boundary and document the effect on case grouping. |
| [SOC Operations Dashboard](https://github.com/mizanurhtx/SOC-Operations-Dashboard) | Local Flask alert queue seeded with 200 synthetic alerts. | Add browser coverage for combined status and username filters. |
| [SIEM Detection Engineering](https://github.com/mizanurhtx/SIEM-Detection-Engineering) | Sigma rules, local fixture checks, hunts, and illustrative backend queries. | Compare backend query results against expected fixture matches when a suitable test tenant is available. |
| [Incident Response and DFIR Lab](https://github.com/mizanurhtx/Incident-Response-and-DFIR-Lab) | Eight synthetic investigations, a timeline builder, and one worked incident report. | Write evidence-cited reports for the Windows endpoint and suspicious PowerShell scenarios. |
| [SOC Operations and Playbooks](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks) | Response procedures with severity and escalation matrices, templates, and synthetic cases. | Exercise one case as a tabletop and record decisions, handoffs, and follow-up changes. |
| [Python Security Automation](https://github.com/mizanurhtx/Python-Security-Automation) | Six local tools for routine investigations, with sample inputs and automated checks. | Add typing where it clarifies public interfaces and exercise the log analyzer against a larger synthetic fixture. |
| [Azure and Entra ID Security Lab](https://github.com/mizanurhtx/Azure-Cloud-Security-Lab) | Reference designs, IaC examples, and locally checked audit-only policy definitions. | Review compiled outputs against a documented inventory of required storage controls. |
| [SOC Analyst Assistance and Evaluation](https://github.com/mizanurhtx/AI-Cybersecurity-Automation) | Deterministic local engine evaluated on bundled fixtures, with an optional provider interface and a stubbed approval path. | Add held-out fixtures and a human review rubric for summary quality. |

The [portfolio site source](docs/index.html) and the [profile README](https://github.com/mizanurhtx) are the recruiter-facing entry points. CI checks the project inventory, local site assets and repository links.
