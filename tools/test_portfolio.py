"""Offline validation for the portfolio inventory and run selection."""
import re
import unittest
from pathlib import Path

import check_links
import check_runs

BASE = Path(check_links.BASE)
SHA = "a" * 40
RUN = {"name": "CI", "head_sha": SHA, "event": "push", "head_branch": "main",
       "id": 1, "status": "completed", "conclusion": "success"}


class PortfolioChecks(unittest.TestCase):
    def test_documentation_and_site_share_inventory(self):
        for name in ("README.md", "ROADMAP.md", "VERIFY.md", "docs/index.html"):
            with self.subTest(name=name):
                body = (BASE / name).read_text(encoding="utf-8")
                repos = {name.removesuffix(".git") for name in check_links.LINK_RE.findall(body)}
                repos.discard("Cybersecurity-Engineering-Portfolio")
                self.assertEqual(repos, check_links.EXPECTED)
        page = (BASE / "docs/index.html").read_text(encoding="utf-8")
        self.assertEqual(page.count('class="project-card"'), len(check_links.EXPECTED))
        self.assertIn(f"<strong>{len(check_links.EXPECTED)}</strong> projects", page)

    def test_local_site_assets_and_anchors(self):
        page = (BASE / "docs/index.html").read_text(encoding="utf-8")
        for url in re.findall(r'(?:src|href)="([^"]+)"', page):
            if url.startswith("#"):
                self.assertIn(f'id="{url[1:]}"', page)
            elif not url.startswith(("https:", "mailto:")):
                self.assertTrue((BASE / "docs" / url).is_file(), url)

    def test_earlier_success_cannot_mask_current_failure(self):
        runs = [RUN, dict(RUN, run_attempt=2, conclusion="failure")]
        self.assertEqual(check_runs.evaluate("lab", SHA, runs)["CI"], "failure")

    def test_unrelated_success_cannot_mask_missing_checks(self):
        runs = [dict(RUN, event="pull_request"), dict(RUN, head_sha="b" * 40),
                dict(RUN, head_branch="dev")]
        self.assertEqual(check_runs.evaluate("lab", SHA, runs)["CI"], "missing")
        results = check_runs.evaluate("SOC-Operations-and-Playbooks", SHA, [RUN])
        self.assertEqual(results["Markdown Lint"], "missing")

    def test_in_progress_and_completed_workflows(self):
        pending = dict(RUN, status="in_progress", conclusion=None)
        self.assertEqual(check_runs.evaluate("lab", SHA, [pending])["CI"], "in_progress")
        replies = iter([{"sha": SHA}, {"workflow_runs": [RUN]}])
        self.assertEqual(check_runs.verify("lab", lambda _: next(replies)), (SHA, {"CI": "success"}))


if __name__ == "__main__":
    unittest.main()
