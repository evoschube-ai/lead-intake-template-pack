import csv
import subprocess
import unittest
from pathlib import Path
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "sample"


class StarterKitTests(unittest.TestCase):
    def test_board_has_operational_fields(self):
        with (SAMPLE / "lead-intake-board.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        required = {
            "received_at",
            "status",
            "customer_name",
            "request",
            "owner",
            "next_action",
            "next_action_date",
            "source",
        }
        self.assertTrue(required.issubset(rows[0]))
        self.assertEqual(rows[0]["customer_name"], "Example Customer")
        self.assertTrue(rows[0]["email_or_phone"].endswith("@example.com"))

    def test_three_response_templates_are_present(self):
        templates = (SAMPLE / "first-reply-templates.md").read_text(encoding="utf-8")
        self.assertEqual(templates.count("```text"), 3)
        self.assertIn("Do not promise timing, pricing, or outcomes", templates)

    def test_setup_is_ten_steps(self):
        setup = (SAMPLE / "SETUP.md").read_text(encoding="utf-8")
        self.assertEqual(sum(line.startswith(tuple(f"{n}." for n in range(1, 11))) for line in setup.splitlines()), 10)

    def test_readme_has_free_download_and_attributed_upgrade(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("releases/latest/download/lead-intake-starter-v1.0.0.zip", readme)
        self.assertIn("utm_source=github-readme-paid", readme)

    def test_release_builder_packages_only_the_starter(self):
        subprocess.run(["python3", "scripts/build_release.py"], cwd=ROOT, check=True)
        archive_path = ROOT / "dist" / "lead-intake-starter-v1.0.0.zip"
        with ZipFile(archive_path) as archive:
            self.assertEqual(
                sorted(archive.namelist()),
                sorted(
                    [
                        "lead-intake-starter/README.md",
                        "lead-intake-starter/lead-intake-board.csv",
                        "lead-intake-starter/first-reply-templates.md",
                        "lead-intake-starter/SETUP.md",
                    ]
                ),
            )


if __name__ == "__main__":
    unittest.main()
