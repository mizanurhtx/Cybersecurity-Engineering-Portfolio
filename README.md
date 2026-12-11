# Cybersecurity Engineering Portfolio

Mizanur Rahman · Houston, TX · [LinkedIn](https://www.linkedin.com/in/mrahmanhtx)

Eight independent projects covering SOC operations, incident response, detection engineering, and defensive automation. Each project README points to a specific artifact or exercise to review.

## Start here

| Project | What to inspect |
|---|---|
| [SOC automation](https://github.com/mizanurhtx/Enterprise-SOC-Automation-SOAR) | Trace a synthetic alert through validation, deduplication, case correlation, and an audited analyst decision. |
| [SOC triage](https://github.com/mizanurhtx/SOC-Operations-Dashboard) | Filter a seeded Flask alert queue and inspect an alert timeline. |
| [Detection engineering](https://github.com/mizanurhtx/SIEM-Detection-Engineering) | Review a Sigma rule against labeled authentication logs. |
| [Incident response](https://github.com/mizanurhtx/Incident-Response-and-DFIR-Lab) | Build a timeline from synthetic evidence and compare it with a worked incident report. |
| [SOC procedures](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks) | Use a phishing case to work through triage, escalation, and evidence collection. |
| [Defensive tooling](https://github.com/mizanurhtx/Python-Security-Automation) | Summarize synthetic logs with a local command-line tool. |
| [Cloud and identity security](https://github.com/mizanurhtx/Azure-Cloud-Security-Lab) | Validate an audit-only policy and review Azure landing-zone and Entra ID design choices. |
| [Analyst assistance](https://github.com/mizanurhtx/AI-Cybersecurity-Automation) | Run a local evaluation of deterministic phishing and alert-analysis workflows. |

## Review an investigation

1. Start with the [authentication detection](https://github.com/mizanurhtx/SIEM-Detection-Engineering/blob/main/sigma/brute-force.yml) and review the fields that drive the match.
2. Open the [SOC dashboard](https://github.com/mizanurhtx/SOC-Operations-Dashboard) and use the alert detail page to identify evidence worth collecting.
3. Read the [escalation matrix](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks/blob/main/escalation-matrix.md) and the [DFIR lab](https://github.com/mizanurhtx/Incident-Response-and-DFIR-Lab) to see how severity, evidence, and timeline feed the response decision.
4. Review the [SOAR implementation](https://github.com/mizanurhtx/Enterprise-SOC-Automation-SOAR/blob/main/app.py) to see how case grouping, credential roles, and approval are enforced.

These repositories use independent fixtures. The walkthrough connects the analyst decisions across projects. Test notes in each repository describe which behaviors are validated locally and where platform verification is still needed.

[Roadmap](ROADMAP.md) · [Security](SECURITY.md) · [License](LICENSE)
