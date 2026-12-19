#!/usr/bin/env python3
"""Validate every skill in skills/.

Checks:
  - SKILL.md exists and starts with YAML frontmatter
  - `name` and `description` are present
  - `name` is kebab-case, <= 64 chars, and equals the folder name
  - `description` is <= 1024 chars and has no angle brackets
  - SKILL.md body is under 500 lines (warning)
  - files referenced as `references/...` or `scripts/...` exist
  - every skill is listed in .claude-plugin/marketplace.json
  - no common personal-info patterns (emails, phone numbers, home paths, keys)

Standard library only. Exit code 1 on any error.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REF_RE = re.compile(r"`((?:references|scripts|assets)/[^`\s]+)`")
PII = {
    "email address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "phone number": re.compile(r"\+?\d[\d\s().-]{8,}\d"),
    "home path": re.compile(r"/(?:Users|home)/[A-Za-z0-9_.-]+"),
    "secret-looking key": re.compile(r"(?:sk|pk|ghp|gho|xox[bp])[-_][A-Za-z0-9]{16,}"),
}
TEXT_SUFFIXES = {".md", ".json", ".txt", ".py", ".sh", ".yml", ".yaml"}

errors, warnings = [], []


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    meta = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" "):
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, text[end + 4:]


def check_skill(folder):
    rel = folder.relative_to(ROOT)
    skill_md = folder / "SKILL.md"
    if not skill_md.exists():
        errors.append(f"{rel}: missing SKILL.md")
        return
    meta, body = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    if meta is None:
        errors.append(f"{rel}/SKILL.md: missing YAML frontmatter")
        return
    name, desc = meta.get("name", ""), meta.get("description", "")
    if not name:
        errors.append(f"{rel}: frontmatter has no name")
    elif not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{rel}: name '{name}' must be kebab-case and <= 64 chars")
    elif name != folder.name:
        errors.append(f"{rel}: name '{name}' must equal folder name '{folder.name}'")
    if not desc:
        errors.append(f"{rel}: frontmatter has no description")
    elif len(desc) > 1024:
        errors.append(f"{rel}: description is {len(desc)} chars (max 1024)")
    elif "<" in desc or ">" in desc:
        errors.append(f"{rel}: description must not contain angle brackets")
    if body.count("\n") > 500:
        warnings.append(f"{rel}: SKILL.md body over 500 lines; move detail to references/")
    for ref in REF_RE.findall(body):
        if "<" in ref:
            continue
        if not (folder / ref).exists():
            errors.append(f"{rel}/SKILL.md: references missing file {ref}")


def check_marketplace(names):
    path = ROOT / ".claude-plugin" / "marketplace.json"
    if not path.exists():
        warnings.append("no .claude-plugin/marketplace.json")
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    listed = {Path(s).name for p in data.get("plugins", []) for s in p.get("skills", [])}
    for n in sorted(names - listed):
        errors.append(f"marketplace.json: skill '{n}' is not listed")
    for n in sorted(listed - names):
        errors.append(f"marketplace.json: lists '{n}' but skills/{n} does not exist")


def check_pii():
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        if ".git" in path.parts or path.name == "validate.py":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for label, pattern in PII.items():
            for match in pattern.findall(text):
                if label == "email address" and match.endswith(("example.com", "example.org")):
                    continue
                if label == "phone number" and sum(c.isdigit() for c in match) < 10:
                    continue
                errors.append(f"{path.relative_to(ROOT)}: possible {label}: {match}")


def main():
    folders = [p for p in sorted(SKILLS.iterdir()) if p.is_dir()] if SKILLS.exists() else []
    if not folders:
        errors.append("no skills found in skills/")
    for folder in folders:
        check_skill(folder)
    check_marketplace({f.name for f in folders})
    check_pii()
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    if errors:
        sys.exit(1)
    print(f"ok: {len(folders)} skill(s) valid")


if __name__ == "__main__":
    main()
