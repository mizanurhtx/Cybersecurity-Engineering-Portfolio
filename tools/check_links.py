#!/usr/bin/env python3
"""Check every repository link in README.md points at a real repository.

The central README links out to the project repositories. A link
that 404s makes the portfolio look abandoned, so this script verifies
each one.

How it verifies depends on where it runs:
  - Locally (the full portfolio tree is checked out): it checks that the
    sibling directory ../<repo>/README.md exists.
  - In CI (only this repo is checked out): it checks the public GitHub
    API for the repository, which needs no token for public repos.

Usage:
    python tools/check_links.py
Exit code 0 when every linked repo is found, 1 otherwise.
"""

import os
import re
import sys
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(BASE, "README.md")
LINK_RE = re.compile(r"https://github\.com/mizanurhtx/([A-Za-z0-9_.-]+)")

# Repositories the README is expected to link to. If a project is added,
# add its repo name here and link it from the README. The central repo
# itself is not in this list — a README does not link to itself.
EXPECTED = {
    "The-Missing-Alert",
    "SOC-Operations-and-Playbooks",
    "SIEM-Detection-Engineering",
    "Incident-Response-and-DFIR-Lab",
    "Python-Security-Automation",
    "Azure-Cloud-Security-Lab",
    "AI-Cybersecurity-Automation",
    "SOC-Operations-Dashboard",
    "Enterprise-SOC-Automation-SOAR",
}


def check_local(name):
    path = os.path.join(BASE, "..", name, "README.md")
    return os.path.isfile(path)


def check_remote(name):
    url = f"https://api.github.com/repos/mizanurhtx/{name}"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status == 200
    except Exception as e:
        print(f"     API check failed for {name}: {e}")
        return False


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()
    linked = set(LINK_RE.findall(text))

    missing = EXPECTED - linked
    if missing:
        for name in sorted(missing):
            print(f"FAIL: README does not link to {name}")
        return 1

    failures = 0
    for name in sorted(linked):
        if name not in EXPECTED:
            print(f"WARN: README links to unexpected repo {name}")
        if check_local(name):
            print(f"OK   {name} (local: ../{name}/README.md exists)")
        elif check_remote(name):
            print(f"OK   {name} (remote: exists on github.com/mizanurhtx)")
        else:
            print(f"FAIL {name}: not found locally or on GitHub")
            failures += 1

    if failures:
        return 1
    print(f"\nAll {len(linked)} linked repositories verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
