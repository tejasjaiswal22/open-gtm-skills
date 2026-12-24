#!/usr/bin/env python3
"""Clean a lead list CSV: normalise fields, derive domains, flag bad emails, dedupe.

Standard library only. Usage:

    python3 clean_leads.py leads.csv --out leads_clean.csv

Writes the cleaned CSV and prints a short report. Rows are never deleted:
duplicates are marked in the `duplicate_of` column so you can review them.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from urllib.parse import urlparse

FREE_EMAIL_DOMAINS = {
    "gmail.com", "googlemail.com", "yahoo.com", "yahoo.co.in", "yahoo.co.uk",
    "ymail.com", "outlook.com", "hotmail.com", "hotmail.co.uk", "live.com",
    "msn.com", "icloud.com", "me.com", "mac.com", "aol.com", "proton.me",
    "protonmail.com", "gmx.com", "gmx.de", "mail.com", "yandex.com",
    "yandex.ru", "rediffmail.com", "zohomail.com", "qq.com", "163.com",
    "web.de", "pm.me", "fastmail.com", "hey.com",
}

ROLE_PREFIXES = {
    "info", "sales", "support", "admin", "hello", "contact", "team", "hr",
    "jobs", "careers", "office", "marketing", "billing", "help", "noreply",
    "no-reply", "privacy", "press", "media", "partners", "accounts", "enquiries",
    "inquiries", "service", "webmaster", "postmaster", "abuse",
}

# Common header spellings mapped to a canonical field name.
ALIASES = {
    "email": {"email", "email address", "e-mail", "work email", "business email", "email_address"},
    "first_name": {"first name", "first_name", "firstname", "first", "given name"},
    "last_name": {"last name", "last_name", "lastname", "last", "surname", "family name"},
    "full_name": {"name", "full name", "full_name", "contact name"},
    "company": {"company", "company name", "company_name", "organization", "organisation", "account", "account name"},
    "website": {"website", "company website", "url", "domain", "company domain", "company_domain", "website url"},
    "title": {"title", "job title", "job_title", "position", "role"},
    "linkedin": {"linkedin", "linkedin url", "linkedin_url", "person linkedin url", "linkedin profile"},
}

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+'-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
ADDED_COLUMNS = ["domain", "email_status", "is_free_email", "is_role_email", "duplicate_of"]


def canonical_field(header: str) -> str | None:
    key = re.sub(r"\s+", " ", header.strip().lower())
    for field, names in ALIASES.items():
        if key in names:
            return field
    return None


def map_headers(headers: list[str]) -> dict[str, str]:
    """Return {canonical_field: original_header} for the first match of each field."""
    mapping: dict[str, str] = {}
    for h in headers:
        field = canonical_field(h)
        if field and field not in mapping:
            mapping[field] = h
    return mapping


def clean_text(value: str | None) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", value).strip()


def domain_from_website(value: str) -> str:
    value = clean_text(value).lower()
    if not value:
        return ""
    if "://" not in value:
        value = "http://" + value
    host = urlparse(value).hostname or ""
    if host.startswith("www."):
        host = host[4:]
    return host.strip(".")


def domain_from_email(email: str) -> str:
    return email.rsplit("@", 1)[1].lower() if "@" in email else ""


def email_status(email: str) -> str:
    if not email:
        return "missing"
    return "valid_format" if EMAIL_RE.match(email) else "invalid_format"


def title_case_name(name: str) -> str:
    name = clean_text(name)
    if not name or not (name.isupper() or name.islower()):
        return name  # leave mixed case alone (McDonald, de la Cruz)
    return " ".join(part[:1].upper() + part[1:].lower() for part in name.split(" "))


def clean_rows(rows: list[dict[str, str]], mapping: dict[str, str]) -> list[dict[str, str]]:
    seen_email: dict[str, int] = {}
    seen_person: dict[tuple[str, str, str], int] = {}
    out: list[dict[str, str]] = []

    for index, raw in enumerate(rows, start=2):  # row 1 is the header
        row = {k: clean_text(v) for k, v in raw.items()}

        email_col = mapping.get("email")
        email = row.get(email_col, "").lower() if email_col else ""
        if email_col:
            row[email_col] = email

        for field in ("first_name", "last_name", "full_name"):
            col = mapping.get(field)
            if col:
                row[col] = title_case_name(row.get(col, ""))

        website_col = mapping.get("website")
        domain = domain_from_website(row.get(website_col, "")) if website_col else ""
        status = email_status(email)
        email_domain = domain_from_email(email) if status == "valid_format" else ""
        if not domain and email_domain and email_domain not in FREE_EMAIL_DOMAINS:
            domain = email_domain

        local_part = email.split("@", 1)[0] if status == "valid_format" else ""
        row["domain"] = domain
        row["email_status"] = status
        row["is_free_email"] = "yes" if email_domain in FREE_EMAIL_DOMAINS else "no"
        row["is_role_email"] = "yes" if local_part in ROLE_PREFIXES else "no"

        duplicate_of = ""
        if status == "valid_format":
            if email in seen_email:
                duplicate_of = str(seen_email[email])
            else:
                seen_email[email] = index
        if not duplicate_of:
            first = row.get(mapping.get("first_name", ""), "").lower()
            last = row.get(mapping.get("last_name", ""), "").lower()
            if not (first or last) and mapping.get("full_name"):
                parts = row.get(mapping["full_name"], "").lower().split(" ")
                first, last = parts[0], parts[-1] if len(parts) > 1 else ""
            key = (first, last, domain)
            if first and domain:
                if key in seen_person:
                    duplicate_of = str(seen_person[key])
                else:
                    seen_person[key] = index
        row["duplicate_of"] = duplicate_of
        out.append(row)
    return out


def report(rows: list[dict[str, str]]) -> dict[str, int]:
    return {
        "rows": len(rows),
        "duplicates": sum(1 for r in rows if r["duplicate_of"]),
        "missing_email": sum(1 for r in rows if r["email_status"] == "missing"),
        "invalid_email": sum(1 for r in rows if r["email_status"] == "invalid_format"),
        "free_email": sum(1 for r in rows if r["is_free_email"] == "yes"),
        "role_email": sum(1 for r in rows if r["is_role_email"] == "yes"),
        "missing_domain": sum(1 for r in rows if not r["domain"]),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input", help="input CSV file")
    parser.add_argument("--out", help="output CSV (default: <input>_clean.csv)")
    args = parser.parse_args(argv)

    out_path = args.out or re.sub(r"\.csv$", "", args.input, flags=re.I) + "_clean.csv"
    with open(args.input, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        rows = list(reader)

    mapping = map_headers(headers)
    if "email" not in mapping and "website" not in mapping:
        print("Could not find an email or website column. Headers seen: " + ", ".join(headers), file=sys.stderr)
        return 2

    cleaned = clean_rows(rows, mapping)
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(headers) + [c for c in ADDED_COLUMNS if c not in headers])
        writer.writeheader()
        writer.writerows(cleaned)

    stats = report(cleaned)
    print(f"Wrote {out_path}")
    for key, value in stats.items():
        print(f"  {key.replace('_', ' ')}: {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
