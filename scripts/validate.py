#!/usr/bin/env python3
"""Check that every skill and workflow in the repo follows the house rules.

    python3 scripts/validate.py

Exit code 0 when everything passes. CI runs this on every pull request.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SECRET_RE = re.compile(r"(sk-[A-Za-z0-9]{20,}|xox[abprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|hooks\.slack\.com/services/T[A-Z0-9]{6,}/B[A-Z0-9]{6,}/[A-Za-z0-9]{20,})")
errors: list[str] = []


def err(path: pathlib.Path, message: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    data = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip().strip('"')
    return data


def check_skills() -> int:
    count = 0
    for folder in sorted((ROOT / "skills").iterdir()):
        if not folder.is_dir():
            continue
        count += 1
        skill = folder / "SKILL.md"
        if not skill.exists():
            err(folder, "missing SKILL.md")
            continue
        text = skill.read_text(encoding="utf-8")
        meta = frontmatter(text)
        if meta is None:
            err(skill, "must start with YAML frontmatter between --- lines")
            continue
        name, desc = meta.get("name", ""), meta.get("description", "")
        if name != folder.name:
            err(skill, f"frontmatter name '{name}' must match the folder name '{folder.name}'")
        if not NAME_RE.match(name) or len(name) > 64:
            err(skill, "name must be lowercase words joined by hyphens, 64 characters max")
        if not desc:
            err(skill, "description is required")
        elif len(desc) > 1024:
            err(skill, f"description is {len(desc)} characters; keep it under 1024")
        elif not desc.lower().startswith("use "):
            err(skill, "description should start with 'Use when...' or 'Use to...' so Claude knows when to load it")
        if len(text.splitlines()) > 500:
            err(skill, "SKILL.md is over 500 lines; move detail into a references/ file")
        if SECRET_RE.search(text):
            err(skill, "looks like it contains an API key or webhook secret")
    return count


def check_workflows() -> int:
    count = 0
    for folder in sorted((ROOT / "workflows").iterdir()):
        if not folder.is_dir():
            continue
        count += 1
        wf_path, readme = folder / "workflow.json", folder / "README.md"
        if not NAME_RE.match(folder.name):
            err(folder, "folder name must be lowercase words joined by hyphens")
        if not readme.exists():
            err(folder, "missing README.md")
        if not wf_path.exists():
            err(folder, "missing workflow.json")
            continue
        raw = wf_path.read_text(encoding="utf-8")
        try:
            wf = json.loads(raw)
        except json.JSONDecodeError as exc:
            err(wf_path, f"invalid JSON: {exc}")
            continue
        nodes = wf.get("nodes")
        if not isinstance(nodes, list) or not nodes:
            err(wf_path, "needs a non-empty 'nodes' list")
            continue
        if not isinstance(wf.get("connections"), dict):
            err(wf_path, "needs a 'connections' object")
            continue
        names = {n.get("name") for n in nodes}
        if len(names) != len(nodes):
            err(wf_path, "node names must be unique")
        for node in nodes:
            for key in ("name", "type", "typeVersion", "position", "parameters"):
                if key not in node:
                    err(wf_path, f"node '{node.get('name', '?')}' is missing '{key}'")
            if node.get("credentials"):
                err(wf_path, f"node '{node.get('name')}' has saved credentials; remove them before committing")
        for source, outputs in wf["connections"].items():
            if source not in names:
                err(wf_path, f"connection from unknown node '{source}'")
            for branch in outputs.get("main", []):
                for target in branch or []:
                    if target.get("node") not in names:
                        err(wf_path, f"connection to unknown node '{target.get('node')}'")
        if wf.get("active"):
            err(wf_path, "set \"active\": false before committing")
        if wf.get("pinData"):
            err(wf_path, "remove pinData (it can contain real test data)")
        if SECRET_RE.search(raw):
            err(wf_path, "looks like it contains an API key or a real webhook URL")
    return count


def check_plugin() -> None:
    for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
        path = ROOT / rel
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            err(path, f"missing or invalid: {exc}")


def main() -> int:
    skills = check_skills()
    workflows = check_workflows()
    check_plugin()
    if errors:
        print("Found problems:\n" + "\n".join(f"  - {e}" for e in errors))
        return 1
    print(f"All good: {skills} skills, {workflows} workflows.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
