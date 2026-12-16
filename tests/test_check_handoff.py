from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from tools.check_handoff import check


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = """Task ID: DOC-1
Status: ACTIVE
Owner: Editor
- Current authorized goal and decision source: Fix typo per issue 1
- Allowed write paths: docs/guide.md
- Excluded paths / actions: All other files
- Acceptance criteria: Correct spelling
- Next authorized action: Review diff
- Minimum files to read: docs/guide.md
"""


class HandoffTests(unittest.TestCase):
    def test_complete(self):
        self.assertEqual(list(check(EXAMPLE)), [])

    def test_seed(self):
        seed = (ROOT / "templates/tasks/TASK.md").read_text(encoding="utf-8")
        issues = list(check(seed))
        self.assertEqual(len(issues), 9)
        self.assertTrue(all("fill in" in issue for issue in issues))

    def test_example_does_not_supply_missing_owner(self):
        for fence in ("```", "~~~"):
            doc = EXAMPLE.replace("Owner: Editor", f"{fence}md\nOwner: Editor\n{fence}")
            self.assertEqual(list(check(doc)), ["missing field: Owner"])

    def test_duplicate_and_placeholder(self):
        self.assertEqual(list(check(EXAMPLE + "Owner: tbd\n")),
                         ["line 10: duplicate Owner", "line 10: fill in Owner"])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "task.md"
            for data, expected in [(None, 2), (b"\xff", 2), (b"Owner: PRIVATE_VALUE", 1),
                                   (EXAMPLE.replace("\n", "\r\n").encode("utf-8-sig"), 0)]:
                if data is not None:
                    path.write_bytes(data)
                run = subprocess.run([sys.executable, str(ROOT / "tools/check_handoff.py"),
                                      str(path)], capture_output=True)
                self.assertEqual(run.returncode, expected)
                self.assertNotIn(b"PRIVATE_VALUE", run.stdout + run.stderr)
                if data is not None:
                    self.assertEqual(path.read_bytes(), data)
