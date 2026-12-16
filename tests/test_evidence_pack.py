import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


class EvidencePackCLITests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(ROOT / "evidence_pack.py"), *map(str, args)],
            cwd=ROOT,
            capture_output=True,
            timeout=10,
        )

    def test_sample_generates_the_committed_markdown(self):
        plan = EXAMPLES / "switch-uplink-migration.yml"
        expected = (EXAMPLES / "switch-uplink-migration.md").read_bytes()

        result = self.run_cli(plan)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, expected)
        self.assertEqual(result.stderr, b"")

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "checklist.md"
            result = self.run_cli(plan, "--output", output)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(output.read_bytes(), expected)
            self.assertEqual(result.stdout, b"")

    def test_malformed_yaml_exits_with_a_clear_error(self):
        with tempfile.TemporaryDirectory() as directory:
            plan = Path(directory) / "broken.yml"
            output = Path(directory) / "checklist.md"
            plan.write_text("before_checks: [\n", encoding="utf-8")

            result = self.run_cli(plan, "--output", output)

            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(result.stdout, b"")
            self.assertIn(b"evidence_pack:", result.stderr)
            self.assertIn(b"broken.yml", result.stderr)
            self.assertIn(b"line 2, column 1", result.stderr)
            self.assertNotIn(b"Traceback", result.stderr)
            self.assertFalse(output.exists())

    def test_valid_yaml_with_missing_checks_exits_with_a_clear_error(self):
        with tempfile.TemporaryDirectory() as directory:
            plan = Path(directory) / "incomplete.yml"
            plan.write_text("change_id: CHG-DEMO\ntitle: Example\nscope: Fictional\n", encoding="utf-8")

            result = self.run_cli(plan)

            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(result.stdout, b"")
            self.assertEqual(result.stderr, b"evidence_pack: before_checks must be a nonempty list\n")


if __name__ == "__main__":
    unittest.main()
