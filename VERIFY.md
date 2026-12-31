# Run and test the nine security labs

Use Python 3.12. Each project has its own repository, dependencies and fixtures. Start with a fresh directory for each lab. All exercises use synthetic data or static configuration. No cloud subscription, SIEM account or paid API is required. Initial package installation and the GitHub checks need internet access.

## 1. Start with a reproducible failure

In Windows PowerShell, use Git for Windows to clone the project. If you prefer a ZIP, open the project's GitHub page, choose **Code → Download ZIP**, extract it and open PowerShell inside the folder containing the README. Skip the first two lines when using a ZIP.

```powershell
git clone https://github.com/mizanurhtx/The-Missing-Alert.git
Set-Location The-Missing-Alert
py -3.12 -m venv .venv
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install -r requirements-dev.txt -c constraints.txt
& $python -m unittest discover -v
& $python -m missing_alert check --profile drift --out reports/drift
$LASTEXITCODE
```

The unit suite should pass. The drift exercise deliberately returns 1 with 19 of 20 checks passing. Open `reports/drift/report.md` and locate the excluded eleventh record. Run the mapping control on the same input.

```powershell
& $python -m missing_alert check --profile mapped --out reports/mapped
$LASTEXITCODE
& $python -m missing_alert serve --open
```

Expect exit 0 and 20 passing checks. In the local dashboard select **Field rename**, run the replay and inspect **AUTH-01**. Stop the server with Ctrl+C. For macOS or Linux, use the environment commands in the next section, add `-c constraints.txt` when installing, and use `python -m unittest discover -v` for this project.

## 2. Test any of the other eight labs

Choose a project in the table, download or clone its repository, then open a terminal in that project's root. Use a new virtual environment for each one. The following commands avoid changing the Windows script execution policy.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install -r requirements-dev.txt
& $python -m pytest -q
```

For the table below, replace the leading `python` with `& $python`. For Python Security Automation only, set `$env:PYTHONPATH = "src"` in that terminal first.

### macOS or Linux

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

For Python Security Automation only, run `export PYTHONPATH=src` first. Use `deactivate` when you finish.

## 3. Compare results

The linked runs are a snapshot from December 31, 2026. The nine suites contain 218 tests, counted once per project. Browser, container, infrastructure and sample checks are separate. Each link opens a specific GitHub Actions run on main.

| Lab | Exercise | Expected result | Test run |
|---|---|---|---|
| [The Missing Alert](https://github.com/mizanurhtx/The-Missing-Alert) | `python -m missing_alert check --profile mapped` | All 20 replay checks pass. Repeat with `--profile drift` for a controlled failure. | [38 passed](https://github.com/mizanurhtx/The-Missing-Alert/actions/runs/52919279109) |
| [SOC playbooks](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks) | `python tools/check_ticket.py cases/handoff.json` | The SEV-2 handoff passes. Change the severity in a copy to SEV-1 to trigger two missing notification records. | [10 passed](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks/actions/runs/52918655683) |
| [SIEM detections](https://github.com/mizanurhtx/SIEM-Detection-Engineering) | `python tools/replay_auth.py datasets/controls/threshold.jsonl --expect 1` | One alert. Run `python tools/replay_auth.py --expect 0` for the quiet control. | [16 passed](https://github.com/mizanurhtx/SIEM-Detection-Engineering/actions/runs/52918831329) |
| [Incident response and DFIR](https://github.com/mizanurhtx/Incident-Response-and-DFIR-Lab) | `python tools/timeline_builder.py --scenario 01 --markdown` | 13 observations in UTC. Omit the scenario filter for all 102. | [9 passed](https://github.com/mizanurhtx/Incident-Response-and-DFIR-Lab/actions/runs/52918521841) |
| [Python security tools](https://github.com/mizanurhtx/Python-Security-Automation) | `python -m security_tools.log_analyzer samples/sample.log.jsonl` | Set the source path first as shown below. Expect 10 events and four findings. | [61 passed](https://github.com/mizanurhtx/Python-Security-Automation/actions/runs/52918512118) |
| [Azure security](https://github.com/mizanurhtx/Azure-Cloud-Security-Lab) | `python tools/policy_validate.py` | Three audit-only policies pass. CI also compiles Bicep and validates Terraform. | [10 passed](https://github.com/mizanurhtx/Azure-Cloud-Security-Lab/actions/runs/52918532276) |
| [Analyst assistance](https://github.com/mizanurhtx/AI-Cybersecurity-Automation) | `python evaluations/evaluation.py` | 20 check groups pass with zero processing failures. | [42 passed](https://github.com/mizanurhtx/AI-Cybersecurity-Automation/actions/runs/52918544951) |
| [SOC dashboard](https://github.com/mizanurhtx/SOC-Operations-Dashboard) | `python app.py` | Open [the queue](http://127.0.0.1:5000) on a new database for 200 synthetic alerts. Stop with Ctrl+C. | [18 passed](https://github.com/mizanurhtx/SOC-Operations-Dashboard/actions/runs/52919095338) |
| [SOC automation](https://github.com/mizanurhtx/Enterprise-SOC-Automation-SOAR) | `python -m samples.review` | Two events, three audit entries and a blocked stale decision. | [14 passed](https://github.com/mizanurhtx/Enterprise-SOC-Automation-SOAR/actions/runs/52919104049) |

## 4. Check for changes

From the **portfolio index** directory, run `python tools/check_runs.py` or `py -3.12 tools/check_runs.py`. The script reads public GitHub API metadata for the nine lab repositories. It compares each current main commit to its push workflows. A successful run on an old revision cannot make a new revision pass.

| Exit | Meaning | Next step |
|---|---|---|
| 0 | All expected checks succeeded | Open any lab to examine its evidence. |
| 1 | A workflow failed, is still running or has no matching result | Open that repository's Actions tab and compare the commit. |
| 2 | Results could not be verified | Check connectivity and public API rate limits. Wait before retrying. |

Run `python -m unittest discover -s tools -v` in this repository to test the portfolio inventory, site links and workflow selection offline. The separate profile check validates the destinations on the GitHub profile.

## Scope and troubleshooting

- If Python cannot import a module, confirm the current folder contains the project README and use the same virtual environment for installation and execution.
- To repeat a dashboard exercise with fresh data, set `$env:DB_PATH = "second-demo.db"` to an unused path in PowerShell. Keep the earlier database for comparison.
- Treat the lab results as checks of documented examples. Production readiness still requires authorized integration tests, field mapping, tuning, access controls and evidence handling appropriate to the environment.
- Keep private logs, tokens, credentials and case exports out of public repositories. Use the bundled data for demonstrations.
