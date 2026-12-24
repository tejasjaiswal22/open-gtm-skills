import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "deliverability-doctor" / "scripts" / "doctor.py"
spec = importlib.util.spec_from_file_location("doctor", SCRIPT)
doctor = importlib.util.module_from_spec(spec)
sys.modules["doctor"] = doctor
spec.loader.exec_module(doctor)

HEALTHY = {
    "acme.io|MX": ["1 aspmx.l.google.com.", "5 alt1.aspmx.l.google.com."],
    "acme.io|TXT": ["v=spf1 include:_spf.google.com ~all", "google-site-verification=abc"],
    "_spf.google.com|TXT": ["v=spf1 include:_netblocks.google.com ~all"],
    "_netblocks.google.com|TXT": ["v=spf1 ip4:35.190.247.0/24 ~all"],
    "_dmarc.acme.io|TXT": ["v=DMARC1; p=quarantine; rua=mailto:dmarc@acme.io"],
    "google._domainkey.acme.io|TXT": ["v=DKIM1; k=rsa; p=MIIBIjANBgkq"],
}


def statuses(report, check):
    return [f.status for f in report.findings if f.check == check]


class DoctorTest(unittest.TestCase):
    def test_healthy_domain_passes(self):
        report = doctor.diagnose("https://www.acme.io/", doctor.StaticResolver(HEALTHY))
        self.assertEqual(report.domain, "acme.io")
        self.assertFalse(report.failed, doctor.render_text(report))
        self.assertIn("pass", statuses(report, "DKIM"))
        lookups = [f for f in report.findings if f.check == "SPF lookups"][0]
        self.assertIn("2 DNS lookup", lookups.message)

    def test_missing_everything_fails(self):
        report = doctor.diagnose("empty.io", doctor.StaticResolver({}))
        self.assertTrue(report.failed)
        self.assertEqual(statuses(report, "MX"), ["fail"])
        self.assertEqual(statuses(report, "SPF"), ["fail"])
        self.assertEqual(statuses(report, "DMARC"), ["fail"])
        self.assertEqual(statuses(report, "DKIM"), ["warn"])

    def test_two_spf_records_and_plus_all(self):
        records = dict(HEALTHY)
        records["acme.io|TXT"] = ["v=spf1 +all", "v=spf1 include:_spf.google.com ~all"]
        report = doctor.diagnose("acme.io", doctor.StaticResolver(records))
        self.assertEqual(statuses(report, "SPF").count("fail"), 2)

    def test_too_many_lookups(self):
        records = dict(HEALTHY)
        includes = " ".join(f"include:s{i}.example.com" for i in range(11))
        records["acme.io|TXT"] = [f"v=spf1 {includes} -all"]
        for i in range(11):
            records[f"s{i}.example.com|TXT"] = ["v=spf1 ip4:1.2.3.4 -all"]
        report = doctor.diagnose("acme.io", doctor.StaticResolver(records))
        self.assertIn("fail", statuses(report, "SPF lookups"))

    def test_all_is_not_counted_as_a_lookup(self):
        count, _ = doctor.count_spf_lookups("v=spf1 ip4:1.2.3.4 a mx/24 -all", doctor.StaticResolver({}))
        self.assertEqual(count, 2)

    def test_broken_include_is_reported(self):
        records = dict(HEALTHY)
        records["acme.io|TXT"] = ["v=spf1 include:gone.example.com -all"]
        report = doctor.diagnose("acme.io", doctor.StaticResolver(records))
        self.assertTrue(any("broken include" in f.message for f in report.findings))

    def test_dmarc_none_warns(self):
        records = dict(HEALTHY)
        records["_dmarc.acme.io|TXT"] = ["v=DMARC1; p=none"]
        report = doctor.diagnose("acme.io", doctor.StaticResolver(records))
        self.assertEqual(statuses(report, "DMARC"), ["warn"])
        self.assertEqual(statuses(report, "DMARC reports"), ["warn"])

    def test_null_mx(self):
        records = dict(HEALTHY)
        records["acme.io|MX"] = ["0 ."]
        report = doctor.diagnose("acme.io", doctor.StaticResolver(records))
        self.assertEqual(statuses(report, "MX"), ["warn"])

    def test_custom_selector_and_revoked_key(self):
        records = dict(HEALTHY)
        del records["google._domainkey.acme.io|TXT"]
        records["custom1._domainkey.acme.io|TXT"] = ["v=DKIM1; p="]
        report = doctor.diagnose("acme.io", doctor.StaticResolver(records), ["custom1"])
        self.assertEqual(statuses(report, "DKIM"), ["fail"])

    def test_unquote_txt(self):
        self.assertEqual(doctor._unquote_txt('"v=spf1 include:a.com " "-all"'), "v=spf1 include:a.com -all")

    def test_cli_offline_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "records.json"
            path.write_text(json.dumps(HEALTHY))
            result = subprocess.run([sys.executable, str(SCRIPT), "acme.io", "--records", str(path), "--json"],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads(result.stdout)
            self.assertFalse(data["failed"])


if __name__ == "__main__":
    unittest.main()
