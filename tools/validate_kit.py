#!/usr/bin/env python3
"""Check the kit against its own promises. Offline, read only.

Counts the numbered checks and limit templates, checks that every one has the
sections the README promises, that every source ID cited exists in
docs/SOURCES.md, and scans every file for the things a public kit must not
contain (long dashes, private paths and links, email addresses, real looking keys).
"""
from __future__ import annotations

import argparse
import glob
import os
import re
import sys
from typing import List, Optional, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan_for_ai_keys  # noqa: E402

EXPECTED_CHECKS = 12
EXPECTED_TEMPLATES = 8
EXPECTED_PLAYBOOKS = 1

CHECK_HEADINGS = [
    "## Why it matters",
    "## What to do",
    "## How you know it passed",
    "## If it fails or you cannot do it",
    "## Paste this to your AI assistant",
    "## Sources",
]
TEMPLATE_HEADINGS = [
    "## Fill in these fields",
    "## Suggested starting number",
    "## How to test it",
    "## Honest limits",
]

# Built from pieces so this file does not contain the strings it forbids.
LONG_DASHES = [chr(0x2014), chr(0x2013), chr(0x2015)]
FORBIDDEN_TEXT = [
    "/Us" + "ers/",
    "drive.goo" + "gle.com",
    "docs.goo" + "gle.com",
    "notion" + ".so",
    "TO" + "DO",
    "lorem" + " ipsum",
]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+\.[A-Za-z]{2,}")
GITHUB_RE = re.compile(r"https?://github\.com/[^\s)>\"'`]+")
ALLOWED_GITHUB = "https://github.com/onittindwani-ai/ai-spend-circuit-breaker-kit"
SOURCE_ID_RE = re.compile(r"\bS\d{2}\b")
SKIP_DIRS = {".git", "__pycache__"}
TEXT_EXT = {".md", ".py", ".json", ".csv", ".yml", ".yaml", ".txt", ".js", ".toml", ""}


def read(path: str) -> str:
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def numbered(folder: str) -> List[str]:
    return sorted(glob.glob(os.path.join(folder, "[0-9][0-9]-*.md")))


def source_ids(root: str) -> set:
    sources = os.path.join(root, "docs", "SOURCES.md")
    ids = set()
    if os.path.exists(sources):
        for line in read(sources).splitlines():
            m = re.match(r"\|\s*(S\d{2})\s*\|", line)
            if m:
                ids.add(m.group(1))
    return ids


def iter_text_files(root: str):
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if os.path.splitext(name)[1] in TEXT_EXT or name in ("LICENSE", "VERSION", ".gitignore"):
                yield os.path.join(current, name)


def check_counts(root: str, errors: List[str]) -> Tuple[int, int, int]:
    checks = numbered(os.path.join(root, "checks"))
    templates = numbered(os.path.join(root, "limit-templates"))
    playbooks = sorted(glob.glob(os.path.join(root, "playbook", "*.md")))
    if len(checks) != EXPECTED_CHECKS:
        errors.append("checks/: expected %d numbered checks, found %d" % (EXPECTED_CHECKS, len(checks)))
    if len(templates) != EXPECTED_TEMPLATES:
        errors.append("limit-templates/: expected %d numbered templates, found %d" % (EXPECTED_TEMPLATES, len(templates)))
    if len(playbooks) != EXPECTED_PLAYBOOKS:
        errors.append("playbook/: expected %d playbook file, found %d" % (EXPECTED_PLAYBOOKS, len(playbooks)))
    for folder, files in (("checks", checks), ("limit-templates", templates)):
        for index, path in enumerate(files, start=1):
            if not os.path.basename(path).startswith("%02d-" % index):
                errors.append("%s: numbering is not 01 to %02d without gaps (see %s)" % (folder, len(files), os.path.basename(path)))
                break
        extra = [f for f in os.listdir(os.path.join(root, folder)) if not re.match(r"^\d\d-.*\.md$", f)]
        if extra:
            errors.append("%s/: unexpected files that would change the count: %s" % (folder, ", ".join(sorted(extra))))
    return len(checks), len(templates), len(playbooks)


def check_sections(root: str, errors: List[str]) -> None:
    for path in numbered(os.path.join(root, "checks")):
        text = read(path)
        name = os.path.relpath(path, root)
        for heading in CHECK_HEADINGS:
            if heading not in text:
                errors.append("%s: missing heading %r" % (name, heading))
        for field in ("Source IDs:", "Last verified:"):
            if field not in text:
                errors.append("%s: missing %r line" % (name, field))
    for path in numbered(os.path.join(root, "limit-templates")):
        text = read(path)
        name = os.path.relpath(path, root)
        for heading in TEMPLATE_HEADINGS:
            if heading not in text:
                errors.append("%s: missing heading %r" % (name, heading))
        for field in ("Source IDs:", "Last verified:"):
            if field not in text:
                errors.append("%s: missing %r line" % (name, field))
    playbook = os.path.join(root, "playbook", "key-rotation-playbook.md")
    if os.path.exists(playbook):
        text = read(playbook)
        for needle in ("Source IDs:", "Last verified:", "## Revoke paths by vendor", "## Tell the vendor"):
            if needle not in text:
                errors.append("playbook/key-rotation-playbook.md: missing %r" % needle)


def check_source_ids(root: str, errors: List[str], warnings: List[str]) -> None:
    known = source_ids(root)
    if not known:
        errors.append("docs/SOURCES.md: no source rows found")
        return
    cited = set()
    for folder in ("checks", "limit-templates", "playbook"):
        for path in glob.glob(os.path.join(root, folder, "*.md")):
            for sid in SOURCE_ID_RE.findall(read(path)):
                cited.add(sid)
                if sid not in known:
                    errors.append("%s: cites %s, which is not in docs/SOURCES.md" % (os.path.relpath(path, root), sid))
    for sid in sorted(known - cited):
        warnings.append("docs/SOURCES.md: %s is never cited by a check, template or the playbook" % sid)


def check_hygiene(root: str, errors: List[str]) -> int:
    scanned = 0
    for path in iter_text_files(root):
        rel = os.path.relpath(path, root)
        try:
            text = read(path)
        except UnicodeDecodeError:
            errors.append("%s: not readable as UTF-8 text" % rel)
            continue
        scanned += 1
        for dash in LONG_DASHES:
            if dash in text:
                errors.append("%s: contains a long dash character" % rel)
                break
        for needle in FORBIDDEN_TEXT:
            if needle in text:
                errors.append("%s: contains forbidden text %r" % (rel, needle))
        for email in EMAIL_RE.findall(text):
            errors.append("%s: contains an email address" % rel)
            break
        for link in GITHUB_RE.findall(text):
            link = link.rstrip(".,;:")
            if link != ALLOWED_GITHUB and "/onittindwani-ai/" in link:
                errors.append("%s: GitHub link is not the repo home page: %s" % (rel, link))
    # Real looking keys: the only allowed findings are the made up ones in sample-data.
    findings, _, _ = scan_for_ai_keys.scan_paths([root])
    for item in findings:
        rel = os.path.relpath(str(item["path"]), root)
        if rel.startswith("sample-data" + os.sep) or rel.startswith("examples" + os.sep):
            continue
        if rel.startswith("tests" + os.sep) and item["kind"] != "prefix-documented":
            continue  # deliberate fake literals; full pattern fixtures are built at run time
        errors.append("%s:%s: key-like value found by the scanner (%s)" % (rel, item["line"], item["kind"]))
    return scanned


def check_readme_numbers(root: str, errors: List[str]) -> None:
    path = os.path.join(root, "README.md")
    if not os.path.exists(path):
        errors.append("README.md is missing")
        return
    text = read(path)
    for phrase in ("%d lockdown checks" % EXPECTED_CHECKS, "%d limit templates" % EXPECTED_TEMPLATES, "key rotation playbook"):
        if phrase not in text:
            errors.append("README.md: does not say %r" % phrase)


def validate(root: str) -> Tuple[List[str], List[str], dict]:
    errors: List[str] = []
    warnings: List[str] = []
    checks, templates, playbooks = check_counts(root, errors)
    check_sections(root, errors)
    check_source_ids(root, errors, warnings)
    scanned = check_hygiene(root, errors)
    check_readme_numbers(root, errors)
    info = {"checks": checks, "limit_templates": templates, "playbooks": playbooks, "files_scanned": scanned}
    return errors, warnings, info


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Check the kit against its own promises. Offline.")
    parser.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))), help="kit folder (default: this kit)")
    args = parser.parse_args(argv)
    errors, warnings, info = validate(os.path.abspath(args.root))
    print("checks: %(checks)d, limit templates: %(limit_templates)d, playbooks: %(playbooks)d, text files scanned: %(files_scanned)d" % info)
    for message in warnings:
        print("WARN  " + message)
    for message in errors:
        print("ERROR " + message)
    if errors:
        print("FAILED with %d error(s)." % len(errors))
        return 1
    print("OK: every count, section, source ID and hygiene check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
