# Cybersecurity Engineering Portfolio

Mizanur Rahman · Houston, TX · [LinkedIn](https://www.linkedin.com/in/mrahmanhtx)

Nine defensive security labs covering SOC operations, detection engineering, incident response and automation. Each lab has a reproducible exercise and automated checks.

[Run and test the labs](VERIFY.md) · [Portfolio website](https://mizanurhtx.github.io/Cybersecurity-Engineering-Portfolio/)

**Featured case** · [The Missing Alert](https://github.com/mizanurhtx/The-Missing-Alert)

An analyst expects an alert after eleven failed sign-ins. A renamed field on one record leaves the count at ten. Inspect the excluded event, apply a field mapping and compare the result against the same evidence.

## Start here

| Project | What to inspect |
|---|---|
| [The Missing Alert](https://github.com/mizanurhtx/The-Missing-Alert) | Replay telemetry and export a report that explains a missed detection. |
| [SOC automation](https://github.com/mizanurhtx/Enterprise-SOC-Automation-SOAR) | Trace a synthetic alert through validation, deduplication, case correlation, and an audited analyst decision. |
| [SOC triage](https://github.com/mizanurhtx/SOC-Operations-Dashboard) | Filter a seeded Flask alert queue and inspect an alert timeline. |
| [Detection engineering](https://github.com/mizanurhtx/SIEM-Detection-Engineering) | Replay quiet and alerting controls for a five-minute correlation. |
| [Incident response](https://github.com/mizanurhtx/Incident-Response-and-DFIR-Lab) | Build a timeline from synthetic evidence and compare it with a worked incident report. |
| [SOC procedures](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks) | Validate a shift handoff against the severity and escalation matrices. |
| [Defensive tooling](https://github.com/mizanurhtx/Python-Security-Automation) | Summarize synthetic logs with a local command-line tool. |
| [Cloud and identity security](https://github.com/mizanurhtx/Azure-Cloud-Security-Lab) | Validate an audit-only policy and review Azure landing-zone and Entra ID design choices. |
| [Analyst assistance](https://github.com/mizanurhtx/AI-Cybersecurity-Automation) | Run a local evaluation of deterministic phishing and alert-analysis workflows. |

## Check the current builds

From this repository, run `python tools/check_runs.py` with Python 3.12 and internet access. It checks the latest main commit of every lab against public GitHub Actions results. It does not execute downloaded code. The [verification guide](VERIFY.md) explains the exit codes and how to run each test suite locally.

## Review an investigation

1. Start with the [authentication detection](https://github.com/mizanurhtx/SIEM-Detection-Engineering/blob/main/sigma/brute-force.yml) and review the fields that drive the match.
2. Open the [SOC dashboard](https://github.com/mizanurhtx/SOC-Operations-Dashboard) and use the alert detail page to identify evidence worth collecting.
3. Read the [escalation matrix](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks/blob/main/escalation-matrix.md) and the [DFIR lab](https://github.com/mizanurhtx/Incident-Response-and-DFIR-Lab) to see how severity, evidence, and timeline feed the response decision.
4. Review the [SOAR implementation](https://github.com/mizanurhtx/Enterprise-SOC-Automation-SOAR/blob/main/app.py) to see how case grouping, credential roles, and approval are enforced.

These repositories use independent fixtures. The walkthrough connects the analyst decisions across projects. Test notes in each repository describe which behaviors are validated locally and where platform verification is still needed.

[Roadmap](ROADMAP.md) · [Security](SECURITY.md) · [License](LICENSE)
