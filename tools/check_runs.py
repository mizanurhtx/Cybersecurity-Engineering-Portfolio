"""Read the current main-branch push results for the nine portfolio labs."""
import json
import re
import sys
from urllib.request import Request, urlopen

from check_links import EXPECTED


def get_json(path):
    request = Request("https://api.github.com/repos/mizanurhtx/" + path,
                      headers={"Accept": "application/vnd.github+json",
                               "User-Agent": "portfolio-verification"})
    with urlopen(request, timeout=15) as response:
        return json.load(response)


def expected_workflows(repo):
    if repo == "The-Missing-Alert":
        return {"Detection assurance"}
    if repo == "SOC-Operations-and-Playbooks":
        return {"CI", "Markdown Lint"}
    return {"CI"}


def evaluate(repo, sha, runs):
    """Do not count a PR, an older revision, or an earlier rerun as evidence."""
    latest = {}
    for run in runs:
        if (run["head_sha"] != sha or run["event"] != "push"
                or run["head_branch"] != "main"):
            continue
        key = run["name"]
        rank = (run["id"], run.get("run_attempt", 1))
        if key not in latest or rank > latest[key][0]:
            latest[key] = (rank, run)
    results = {}
    for name in sorted(expected_workflows(repo)):
        if name not in latest:
            results[name] = "missing"
            continue
        run = latest[name][1]
        if run["status"] == "completed":
            results[name] = run.get("conclusion") or "unknown"
        else:
            results[name] = run["status"]
    return results


def verify(repo, fetch=get_json):
    sha = fetch(repo + "/commits/main")["sha"]
    if not re.fullmatch("[a-f0-9]{40}", sha):
        raise ValueError("invalid commit id")
    data = fetch(repo + "/actions/runs?event=push&branch=main&head_sha=" + sha)
    return sha, evaluate(repo, sha, data["workflow_runs"])


def main():
    status = 0
    for repo in sorted(EXPECTED):
        try:
            sha, results = verify(repo)
        except (ValueError, OSError, KeyError, TypeError) as exc:
            print(f"UNKNOWN  {repo}: {exc}", file=sys.stderr)
            status = 2
            continue
        ok = all(item == "success" for item in results.values())
        if not ok:
            status = max(status, 1)
        details = ", ".join(f"{name}={state}" for name, state in results.items())
        print(f"{'PASS' if ok else 'CHECK':7}  {repo}  {sha[:10]}  {details}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
