#!/usr/bin/env python3
"""Create the repo's labels and starter issues on GitHub with the gh CLI.

    python3 scripts/create_starter_issues.py --repo OWNER/REPO            # dry run: prints what it would do
    python3 scripts/create_starter_issues.py --repo OWNER/REPO --yes      # really creates them

Safe to re-run: existing labels are left alone and issues with the same title are skipped.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LABELS = {
    "good first issue": ("7057ff", "Small and well-scoped: a great first pull request"),
    "help wanted": ("008672", "Bigger task where help is welcome"),
    "skill": ("1d76db", "A Claude skill"),
    "workflow": ("fbca04", "An n8n workflow"),
    "deliverability-doctor": ("d93f0b", "The deliverability doctor script"),
    "lead-list-cleaner": ("c5def5", "The lead list cleaner script"),
    "docs": ("0075ca", "Documentation and glossary"),
    "translation": ("bfdadc", "Translations"),
    "idea": ("e4e669", "A suggestion to discuss"),
    "bug": ("d73a4a", "Something isn't working"),
}


def gh(*args: str, payload: dict | None = None) -> str:
    cmd = ["gh", "api", *args]
    if payload is not None:
        cmd += ["--input", "-"]
    result = subprocess.run(cmd, input=json.dumps(payload) if payload else None, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip())
    return result.stdout


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True, help="OWNER/REPO")
    parser.add_argument("--yes", action="store_true", help="actually create labels and issues")
    args = parser.parse_args()
    issues = json.loads((ROOT / ".github" / "starter-issues.json").read_text(encoding="utf-8"))

    existing_labels = set()
    existing_titles = set()
    if args.yes:
        existing_labels = {l["name"] for l in json.loads(gh(f"repos/{args.repo}/labels?per_page=100"))}
        for page in range(1, 6):
            batch = json.loads(gh(f"repos/{args.repo}/issues?state=all&per_page=100&page={page}"))
            existing_titles |= {i["title"] for i in batch}
            if len(batch) < 100:
                break

    for name, (color, description) in LABELS.items():
        if name in existing_labels:
            continue
        print(f"label: {name}")
        if args.yes:
            gh(f"repos/{args.repo}/labels", "-X", "POST", payload={"name": name, "color": color, "description": description})

    for issue in issues:
        if issue["title"] in existing_titles:
            print(f"skip (exists): {issue['title']}")
            continue
        print(f"issue: {issue['title']}  [{', '.join(issue['labels'])}]")
        if args.yes:
            gh(f"repos/{args.repo}/issues", "-X", "POST", payload=issue)

    if not args.yes:
        print("\nDry run. Add --yes to create these.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
