#!/usr/bin/env python3
"""Count unique outside contributors with merged pull requests in the last 12 months.

    python3 scripts/count_contributors.py --repo OWNER/REPO [--exclude login1,login2]

Uses the gh CLI. Bots and the repo owner are left out. Prints each contributor
with their merged PR count, then the total.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from collections import Counter


def search(query: str, page: int) -> dict:
    out = subprocess.run(["gh", "api", "-X", "GET", "search/issues", "-f", f"q={query}",
                          "-f", "per_page=100", "-f", f"page={page}"], capture_output=True, text=True)
    if out.returncode != 0:
        raise SystemExit(out.stderr.strip())
    return json.loads(out.stdout)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    parser.add_argument("--exclude", default="", help="comma-separated logins to leave out (maintainers)")
    parser.add_argument("--days", type=int, default=365)
    args = parser.parse_args()

    owner = args.repo.split("/")[0].lower()
    exclude = {owner} | {x.strip().lower() for x in args.exclude.split(",") if x.strip()}
    since = (dt.date.today() - dt.timedelta(days=args.days)).isoformat()
    query = f"repo:{args.repo} is:pr is:merged merged:>={since}"

    authors: Counter[str] = Counter()
    for page in range(1, 11):
        data = search(query, page)
        for item in data.get("items", []):
            user = item.get("user") or {}
            login = user.get("login", "")
            if user.get("type") == "Bot" or login.endswith("[bot]") or login.lower() in exclude:
                continue
            authors[login] += 1
        if len(data.get("items", [])) < 100:
            break

    for login, n in authors.most_common():
        print(f"{login}: {n} merged PR(s)")
    print(f"\nUnique outside contributors since {since}: {len(authors)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
