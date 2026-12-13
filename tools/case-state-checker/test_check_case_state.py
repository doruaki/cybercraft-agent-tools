import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).parent
CHECKER = HERE / "check_case_state.py"
SAMPLE = (HERE / "examples" / "demo-site.md").read_text(encoding="utf-8")


def run(text):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "case.md"
        path.write_text(text, encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(CHECKER), str(path)],
            capture_output=True,
            text=True,
        )


class CaseStateCheckerTest(unittest.TestCase):
    def test_sample_passes(self):
        result = run(SAMPLE)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("PASS", result.stdout)
        self.assertIn("evidence_rows=3 unique_src=3", result.stdout)

    def test_other_case_id_fails(self):
        result = run(SAMPLE.replace("#case-demo-site src=builder", "#case-other src=builder"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("expected only #case-demo-site", result.stdout)

    def test_duplicate_evidence_source_is_counted_once(self):
        text = SAMPLE.replace("src=builder-report-20260115", "src=preview-check-20260115")
        result = run(text)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("evidence_rows=3 unique_src=2", result.stdout)
        self.assertIn("duplicate_src=preview-check-20260115", result.stdout)

    def test_ai_judgment_in_fact_fails(self):
        result = run(SAMPLE.replace("The preview returned", "AI_JUDGMENT: the preview returned"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("AI_JUDGMENT found in FACT", result.stdout)

    def test_superseded_without_replacement_fails(self):
        result = run(SAMPLE.replace("status=active", "status=superseded"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing superseded_by=", result.stdout)


if __name__ == "__main__":
    unittest.main()
