#!/usr/bin/env python3
"""Deliverability doctor: check a sending domain's MX, SPF, DKIM and DMARC records
and explain each problem in plain words, with a fix.

Standard library only. DNS is looked up over HTTPS (Google, then Cloudflare).

    python3 doctor.py example.com
    python3 doctor.py example.com --selector s1 --json
    python3 doctor.py example.com --records records.json   # offline, for tests or pasted data

The --records file maps "name|TYPE" to a list of answer strings, for example:
    {"example.com|MX": ["10 mx.example.com."], "example.com|TXT": ["v=spf1 -all"]}

Exit code: 0 if nothing failed, 1 if any check failed, 2 on usage or network errors.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass, field

DOH_ENDPOINTS = ("https://dns.google/resolve", "https://cloudflare-dns.com/dns-query")
TYPE_CODES = {"TXT": 16, "MX": 15, "CNAME": 5}

# Selectors used by common senders. Add yours with --selector.
COMMON_DKIM_SELECTORS = (
    "google",            # Google Workspace
    "selector1", "selector2",  # Microsoft 365
    "k1", "k2", "k3",    # Mailchimp / Mandrill and others
    "s1", "s2",          # SendGrid
    "default", "dkim", "mail", "smtp", "email",
    "mandrill", "zoho", "zmail", "protonmail", "protonmail2", "protonmail3",
    "mxvault", "everlytickey1", "everlytickey2", "hs1", "hs2",  # HubSpot
    "sig1", "fm1", "fm2", "fm3",  # iCloud, Fastmail
    "amazonses", "pm", "smtpapi", "cm",
)



def _is_lookup_term(term: str) -> bool:
    """True for SPF terms that cost a DNS lookup: a, mx, ptr, include, exists, redirect."""
    if term.startswith(("include:", "exists:", "redirect=")):
        return True
    for mech in ("a", "mx", "ptr"):
        if term == mech or term.startswith(mech + ":") or term.startswith(mech + "/"):
            return True
    return False


class DNSError(Exception):
    pass


class Resolver:
    """Looks up records over DNS-over-HTTPS. Returns a list of answer strings."""

    def __init__(self, timeout: float = 8.0):
        self.timeout = timeout
        self.cache: dict[tuple[str, str], list[str]] = {}

    def query(self, name: str, rtype: str) -> list[str]:
        key = (name.lower(), rtype)
        if key in self.cache:
            return self.cache[key]
        last_error: Exception | None = None
        for endpoint in DOH_ENDPOINTS:
            url = endpoint + "?" + urllib.parse.urlencode({"name": name, "type": rtype})
            req = urllib.request.Request(url, headers={"accept": "application/dns-json", "user-agent": "deliverability-doctor"})
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    data = json.load(resp)
            except Exception as exc:  # try the next endpoint
                last_error = exc
                continue
            answers = [a.get("data", "") for a in data.get("Answer", []) if a.get("type") == TYPE_CODES[rtype]]
            result = [_unquote_txt(a) if rtype == "TXT" else a for a in answers]
            self.cache[key] = result
            return result
        raise DNSError(f"Could not look up {rtype} for {name}: {last_error}")


class StaticResolver(Resolver):
    """Answers from a dict, for offline use and tests."""

    def __init__(self, records: dict[str, list[str]]):
        super().__init__()
        self.records = {k.lower(): v for k, v in records.items()}

    def query(self, name: str, rtype: str) -> list[str]:
        return list(self.records.get(f"{name}|{rtype}".lower(), []))


def _unquote_txt(data: str) -> str:
    """DoH returns TXT data as one or more quoted strings; join them."""
    data = data.strip()
    if '"' not in data:
        return data
    parts, buf, inside = [], [], False
    for ch in data:
        if ch == '"':
            if inside:
                parts.append("".join(buf))
                buf = []
            inside = not inside
        elif inside:
            buf.append(ch)
    return "".join(parts)


@dataclass
class Finding:
    check: str
    status: str  # pass, warn, fail, info
    message: str
    fix: str = ""


@dataclass
class Report:
    domain: str
    findings: list[Finding] = field(default_factory=list)
    records: dict[str, list[str]] = field(default_factory=dict)

    def add(self, check: str, status: str, message: str, fix: str = "") -> None:
        self.findings.append(Finding(check, status, message, fix))

    @property
    def failed(self) -> bool:
        return any(f.status == "fail" for f in self.findings)


# ---------- MX ----------

def check_mx(domain: str, resolver: Resolver, report: Report) -> None:
    mx = resolver.query(domain, "MX")
    report.records["mx"] = mx
    if not mx:
        report.add("MX", "fail", "No MX records. This domain can't receive email, so replies bounce and many filters distrust it.",
                   "Add MX records from your email provider (for example Google Workspace or Microsoft 365).")
    elif any(r.split()[1:] == ["."] for r in mx):
        report.add("MX", "warn", "A null MX record says this domain doesn't accept mail.", "Remove it if you send from this domain and expect replies.")
    else:
        report.add("MX", "pass", f"{len(mx)} MX record(s) found: " + ", ".join(sorted(mx)))


# ---------- SPF ----------

def spf_records(name: str, resolver: Resolver) -> list[str]:
    return [t for t in resolver.query(name, "TXT") if t.lower().startswith("v=spf1")]


def count_spf_lookups(record: str, resolver: Resolver, depth: int = 0, seen: set[str] | None = None) -> tuple[int, list[str]]:
    """Count DNS-querying mechanisms, following include: and redirect= (RFC 7208 limit is 10)."""
    seen = seen if seen is not None else set()
    notes: list[str] = []
    count = 0
    for term in record.split()[1:]:
        t = term.lower().lstrip("+-~?")
        if not _is_lookup_term(t):
            continue
        count += 1
        if t.startswith("ptr"):
            notes.append("uses ptr, which is deprecated and slow")
        target = ""
        if t.startswith("include:"):
            target = t.split(":", 1)[1]
        elif t.startswith("redirect="):
            target = t.split("=", 1)[1]
        if target and depth < 10 and target not in seen:
            seen.add(target)
            try:
                nested = spf_records(target, resolver)
            except DNSError:
                notes.append(f"could not look up {target}")
                continue
            if not nested:
                notes.append(f"{target} has no SPF record (a broken include)")
                continue
            sub_count, sub_notes = count_spf_lookups(nested[0], resolver, depth + 1, seen)
            count += sub_count
            notes.extend(sub_notes)
    return count, notes


def check_spf(domain: str, resolver: Resolver, report: Report) -> None:
    records = spf_records(domain, resolver)
    report.records["spf"] = records
    if not records:
        report.add("SPF", "fail", "No SPF record. Receivers can't tell which servers may send for you.",
                   'Add one TXT record, for example "v=spf1 include:_spf.google.com -all" for Google Workspace. Add an include for each tool that sends as you.')
        return
    if len(records) > 1:
        report.add("SPF", "fail", f"{len(records)} SPF records found. More than one makes SPF fail everywhere.",
                   "Merge them into a single v=spf1 record.")
    record = records[0]
    terms = record.lower().split()
    all_term = next((t for t in terms if t.lstrip("+-~?") == "all"), None)
    if all_term is None and not any(t.startswith("redirect=") for t in terms):
        report.add("SPF", "warn", "SPF has no 'all' at the end, so it doesn't say what to do with other senders.", "End the record with -all (strict) or ~all (soft).")
    elif all_term in ("+all", "all"):
        report.add("SPF", "fail", "SPF ends in +all, which lets anyone send as you.", "Change +all to -all or ~all.")
    elif all_term == "?all":
        report.add("SPF", "warn", "SPF ends in ?all (neutral), which gives receivers no guidance.", "Change it to ~all or -all.")
    elif all_term == "~all":
        report.add("SPF", "pass", "SPF found and ends in ~all (soft fail). That's common and fine while DMARC does the enforcing.")
    elif all_term == "-all":
        report.add("SPF", "pass", "SPF found and ends in -all (strict).")
    lookups, notes = count_spf_lookups(record, resolver)
    if lookups > 10:
        report.add("SPF lookups", "fail", f"SPF needs {lookups} DNS lookups. The limit is 10, so SPF returns an error (permerror).",
                   "Remove includes for tools you no longer use, or replace includes with ip4:/ip6: ranges.")
    elif lookups >= 8:
        report.add("SPF lookups", "warn", f"SPF needs {lookups} of the 10 allowed DNS lookups. One more tool could break it.", "Trim unused includes now.")
    else:
        report.add("SPF lookups", "pass", f"SPF needs {lookups} DNS lookup(s), under the limit of 10.")
    for note in notes:
        report.add("SPF lookups", "warn", f"SPF {note}.")


# ---------- DMARC ----------

def parse_tags(record: str) -> dict[str, str]:
    tags = {}
    for part in record.split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            tags[k.strip().lower()] = v.strip()
    return tags


def check_dmarc(domain: str, resolver: Resolver, report: Report) -> None:
    records = [t for t in resolver.query(f"_dmarc.{domain}", "TXT") if t.lower().startswith("v=dmarc1")]
    report.records["dmarc"] = records
    if not records:
        report.add("DMARC", "fail", "No DMARC record. Gmail and Yahoo require one for bulk senders, and it protects your domain from spoofing.",
                   'Start with a TXT record at _dmarc.' + domain + ': "v=DMARC1; p=none; rua=mailto:dmarc@' + domain + '". Move to p=quarantine once reports look clean.')
        return
    if len(records) > 1:
        report.add("DMARC", "fail", "More than one DMARC record. Receivers may ignore all of them.", "Keep a single record.")
    tags = parse_tags(records[0])
    policy = tags.get("p", "").lower()
    if policy == "reject":
        report.add("DMARC", "pass", "DMARC policy is reject (strongest protection).")
    elif policy == "quarantine":
        report.add("DMARC", "pass", "DMARC policy is quarantine (spoofed mail goes to spam).")
    elif policy == "none":
        report.add("DMARC", "warn", "DMARC policy is none: you get reports, but spoofed mail is still delivered.",
                   "After a few weeks of clean reports, change p=none to p=quarantine.")
    else:
        report.add("DMARC", "fail", f"DMARC policy is missing or invalid (p={policy or 'missing'}).", "Set p=none, p=quarantine or p=reject.")
    if "rua" not in tags:
        report.add("DMARC reports", "warn", "No rua address, so you get no reports on who sends as you.",
                   "Add rua=mailto:<an inbox or a free DMARC report service> to the record.")
    else:
        report.add("DMARC reports", "pass", f"Aggregate reports go to {tags['rua']}.")
    pct = tags.get("pct")
    if pct and pct != "100":
        report.add("DMARC", "info", f"pct={pct}: the policy applies to only {pct}% of failing mail.")


# ---------- DKIM ----------

def check_dkim(domain: str, resolver: Resolver, report: Report, selectors: list[str]) -> None:
    found = {}
    for sel in selectors:
        try:
            txts = resolver.query(f"{sel}._domainkey.{domain}", "TXT")
        except DNSError:
            continue
        keys = [t for t in txts if "p=" in t.replace(" ", "").lower()]
        if keys:
            found[sel] = keys[0]
    report.records["dkim"] = [f"{s}: {k[:60]}..." if len(k) > 60 else f"{s}: {k}" for s, k in found.items()]
    if not found:
        report.add("DKIM", "warn", f"No DKIM key found under {len(selectors)} common selectors. You may use a selector this tool doesn't know.",
                   "Find the selector in your email provider's settings (or in a sent email's DKIM-Signature header, s=...) and run again with --selector.")
        return
    for sel, key in found.items():
        tags = parse_tags(key)
        if tags.get("p", "x") == "":
            report.add("DKIM", "fail", f"DKIM selector '{sel}' has an empty key (p=), which means the key was revoked.", "Publish the current key from your provider.")
        else:
            report.add("DKIM", "pass", f"DKIM key found for selector '{sel}'.")


# ---------- runner ----------

def diagnose(domain: str, resolver: Resolver, extra_selectors: list[str] | None = None) -> Report:
    domain = domain.strip().lower().rstrip(".")
    if domain.startswith("http"):
        domain = urllib.parse.urlparse(domain).hostname or domain
    if domain.startswith("www."):
        domain = domain[4:]
    report = Report(domain)
    selectors = list(dict.fromkeys((extra_selectors or []) + list(COMMON_DKIM_SELECTORS)))
    for check in (check_mx, check_spf, check_dmarc):
        check(domain, resolver, report)
    check_dkim(domain, resolver, report, selectors)
    return report


ICONS = {"pass": "PASS", "warn": "WARN", "fail": "FAIL", "info": "INFO"}


def render_text(report: Report) -> str:
    lines = [f"Deliverability check for {report.domain}", ""]
    for f in report.findings:
        lines.append(f"[{ICONS[f.status]}] {f.check}: {f.message}")
        if f.fix:
            lines.append(f"       Fix: {f.fix}")
    counts = {s: sum(1 for f in report.findings if f.status == s) for s in ("fail", "warn", "pass")}
    lines += ["", f"{counts['fail']} failed, {counts['warn']} warnings, {counts['pass']} passed."]
    lines.append("This checks DNS setup only. Inbox placement also depends on list quality, volume and content.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a domain's MX, SPF, DKIM and DMARC records.")
    parser.add_argument("domain")
    parser.add_argument("--selector", action="append", default=[], help="DKIM selector to check first (repeatable)")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    parser.add_argument("--records", help="JSON file of DNS answers to use instead of live lookups")
    args = parser.parse_args(argv)

    if args.records:
        with open(args.records, encoding="utf-8") as f:
            resolver: Resolver = StaticResolver(json.load(f))
    else:
        resolver = Resolver()
    try:
        report = diagnose(args.domain, resolver, args.selector)
    except DNSError as exc:
        print(f"DNS lookup failed: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps({"domain": report.domain, "failed": report.failed,
                          "findings": [asdict(f) for f in report.findings], "records": report.records}, indent=2))
    else:
        print(render_text(report))
    return 1 if report.failed else 0


if __name__ == "__main__":
    sys.exit(main())
