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


    def test_rejects_invalid_plan_shapes_and_text(self):
        header = "change_id: CHG-DEMO\ntitle: Example\nscope: Fictional\n"
        cases = (
            ("- before\n- after\n", "the plan must be a YAML mapping"),
            (header + "before_checks: []\n", "before_checks must be a nonempty list"),
            (header + "before_checks: [check link]\n", "before_checks[1] must contain a check and evidence"),
            (
                header + "before_checks: [{check: ' ', evidence: Link status}]\n",
                "before_checks[1].check must be a nonempty, single-line string",
            ),
            (
                header + 'before_checks: [{check: Check link, evidence: "First\\nSecond"}]\n',
                "before_checks[1].evidence must be a nonempty, single-line string",
            ),
        )
        with tempfile.TemporaryDirectory() as directory:
            plan = Path(directory) / "invalid.yml"
            for contents, message in cases:
                with self.subTest(message=message):
                    plan.write_text(contents, encoding="utf-8")
                    result = self.run_cli(plan)
                    self.assertEqual(result.returncode, 2, result.stderr)
                    self.assertEqual(result.stdout, b"")
                    self.assertEqual(result.stderr.decode().strip(), f"evidence_pack: {message}")

    def test_refuses_to_overwrite_the_input_plan(self):
        original = (EXAMPLES / "switch-uplink-migration.yml").read_bytes()
        with tempfile.TemporaryDirectory() as directory:
            plan = Path(directory) / "plan.yml"
            plan.write_bytes(original)
            result = self.run_cli(plan, "--output", plan)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn(b"output must use a different path", result.stderr)
            self.assertEqual(plan.read_bytes(), original)

    def test_unwritable_output_returns_a_clear_error(self):
        plan = EXAMPLES / "switch-uplink-migration.yml"
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "missing-directory" / "checklist.md"
            result = self.run_cli(plan, "--output", output)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(result.stdout, b"")
            self.assertIn(b"evidence_pack:", result.stderr)
            self.assertIn(b"checklist.md", result.stderr)
            self.assertNotIn(b"Traceback", result.stderr)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
