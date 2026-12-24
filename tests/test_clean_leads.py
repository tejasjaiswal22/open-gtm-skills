import csv
import importlib.util
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "lead-list-cleaner" / "scripts" / "clean_leads.py"
spec = importlib.util.spec_from_file_location("clean_leads", SCRIPT)
clean_leads = importlib.util.module_from_spec(spec)
sys.modules["clean_leads"] = clean_leads
spec.loader.exec_module(clean_leads)


class CleanLeadsTest(unittest.TestCase):
    def test_domain_from_website(self):
        self.assertEqual(clean_leads.domain_from_website("https://www.Acme.io/pricing"), "acme.io")
        self.assertEqual(clean_leads.domain_from_website("acme.io"), "acme.io")
        self.assertEqual(clean_leads.domain_from_website(""), "")

    def test_header_mapping(self):
        mapping = clean_leads.map_headers(["Work Email", "First Name", "Company Domain"])
        self.assertEqual(mapping, {"email": "Work Email", "first_name": "First Name", "website": "Company Domain"})

    def test_title_case_only_when_all_one_case(self):
        self.assertEqual(clean_leads.title_case_name("PRIYA SHARMA"), "Priya Sharma")
        self.assertEqual(clean_leads.title_case_name("McDonald"), "McDonald")

    def test_flags_and_duplicates(self):
        rows = [
            {"Email": " Priya@Acme.io ", "First Name": "priya", "Last Name": "sharma", "Website": ""},
            {"Email": "priya@acme.io", "First Name": "Priya", "Last Name": "Sharma", "Website": "acme.io"},
            {"Email": "info@beta.com", "First Name": "", "Last Name": "", "Website": "beta.com"},
            {"Email": "sam@gmail.com", "First Name": "Sam", "Last Name": "Lee", "Website": ""},
            {"Email": "not-an-email", "First Name": "Ana", "Last Name": "Diaz", "Website": "gamma.co"},
            {"Email": "", "First Name": "Ana", "Last Name": "Diaz", "Website": "https://www.gamma.co"},
        ]
        mapping = clean_leads.map_headers(list(rows[0].keys()))
        out = clean_leads.clean_rows(rows, mapping)
        self.assertEqual(out[0]["Email"], "priya@acme.io")
        self.assertEqual(out[0]["First Name"], "Priya")
        self.assertEqual(out[0]["domain"], "acme.io")
        self.assertEqual(out[1]["duplicate_of"], "2")
        self.assertEqual(out[2]["is_role_email"], "yes")
        self.assertEqual(out[3]["is_free_email"], "yes")
        self.assertEqual(out[3]["domain"], "")
        self.assertEqual(out[4]["email_status"], "invalid_format")
        self.assertEqual(out[5]["email_status"], "missing")
        self.assertEqual(out[5]["duplicate_of"], "6")  # same person and domain as row 6

    def test_cli_writes_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = pathlib.Path(tmp) / "leads.csv"
            src.write_text("Email,Company\nA@x.com,X\na@x.com,X\n", encoding="utf-8")
            result = subprocess.run([sys.executable, str(SCRIPT), str(src)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            with open(pathlib.Path(tmp) / "leads_clean.csv", newline="") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(rows[1]["duplicate_of"], "2")
            self.assertIn("duplicates: 1", result.stdout)


if __name__ == "__main__":
    unittest.main()
