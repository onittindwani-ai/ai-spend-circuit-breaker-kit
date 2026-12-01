#!/usr/bin/env python3
"""Scan folders or files for AI provider keys. Offline, read only.

It never sends anything anywhere and never prints a full key: findings show the
file, the line, a short masked start and the length. A clean scan does not
prove you are safe; it only checks the patterns below.

Three kinds of finding:
  name              a setting named like an AI key (for example ANTHROPIC_API_KEY)
                    with a real looking value written in the file
  prefix-documented the value starts with a key prefix shown in a vendor page
                    this kit read (see docs/SOURCES.md)
  prefix-guess      the value starts with a common prefix that no page this kit
                    read confirms (docs/05-UNVERIFIED-ITEMS.md). Treat as a lead.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from typing import Dict, Iterator, List, Optional, Tuple

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".tox", ".idea"}
DEFAULT_MAX_BYTES = 1_000_000

# Prefixes. "documented" means a vendor page opened for this kit shows it.
PREFIXES = [
    ("anthropic", "prefix-documented", re.compile(r"sk-ant-api03-[A-Za-z0-9_\-]{16,}")),
    ("openrouter", "prefix-documented", re.compile(r"sk-or-v1-[A-Za-z0-9]{16,}")),
    ("google", "prefix-guess", re.compile(r"AIza[0-9A-Za-z_\-]{30,}")),
    ("groq", "prefix-guess", re.compile(r"gsk_[A-Za-z0-9]{20,}")),
    ("aws", "prefix-guess", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("generic", "prefix-guess", re.compile(r"sk-(?!ant-api03-|or-v1-)[A-Za-z0-9_\-]{20,}")),
]

# Setting names. Railway's report says the attacker "queried variable names for
# AI provider keys", so the name is the first thing to look for.
VENDOR_WORDS = (
    "OPENAI|ANTHROPIC|CLAUDE|GEMINI|GROQ|MISTRAL|OPENROUTER|BEDROCK|COHERE|"
    "DEEPSEEK|PERPLEXITY|TOGETHER|XAI|AZURE_OPENAI|GOOGLE_API|GENERATIVE"
)
NAME_RE = re.compile(
    r"(?P<name>[A-Za-z0-9_.\-]{3,})[\"']?\s*(?:=|:)\s*"
    r"(?P<q>[\"'`]?)(?P<value>[^\s\"'`#,;]{8,})",
)
VENDOR_RE = re.compile(VENDOR_WORDS, re.IGNORECASE)
SECRET_WORD_RE = re.compile(r"KEY|TOKEN|SECRET", re.IGNORECASE)


def looks_like_ai_key_name(name: str) -> bool:
    """A setting name that mentions an AI vendor and a key, token or secret."""
    return bool(VENDOR_RE.search(name) and SECRET_WORD_RE.search(name))


# Names shown in a vendor page this kit read; the rest are common conventions.
DOCUMENTED_NAMES = {"ANTHROPIC_API_KEY", "AWS_BEARER_TOKEN_BEDROCK"}

PLACEHOLDER_RE = re.compile(
    r"^(\$|\{\{|<|%|\.\.\.|your[_\-]|xxx|changeme|none$|null$|true$|false$|"
    r"undefined$|\*+$|process\.env|os\.|getenv|env\()",
    re.IGNORECASE,
)


def mask(value: str) -> str:
    """Show only the first few characters and the length. Never the end."""
    shown = value[: min(4, max(1, len(value) // 4))]
    return "%s... (length %d)" % (shown, len(value))


def _clean_value(value: str) -> str:
    return value.rstrip(")]}>")


def scan_text(text: str, path: str = "<text>") -> List[Dict[str, object]]:
    findings: List[Dict[str, object]] = []
    for number, line in enumerate(text.splitlines(), start=1):
        if len(line) > 2000:
            line = line[:2000]
        used: List[Tuple[int, int]] = []
        prefix_hits: List[Dict[str, object]] = []
        for vendor, confidence, pattern in PREFIXES:
            for match in pattern.finditer(line):
                span = match.span()
                if any(not (span[1] <= u[0] or span[0] >= u[1]) for u in used):
                    continue
                used.append(span)
                prefix_hits.append(
                    {
                        "path": path,
                        "line": number,
                        "kind": confidence,
                        "vendor": vendor,
                        "name": "",
                        "masked": mask(match.group(0)),
                        "length": len(match.group(0)),
                        "_span": span,
                    }
                )
        for match in NAME_RE.finditer(line):
            value = _clean_value(match.group("value"))
            if len(value) < 8 or PLACEHOLDER_RE.match(value):
                continue
            if any(ch in value for ch in "()[]"):
                continue
            name = match.group("name")
            if not looks_like_ai_key_name(name):
                continue
            vspan = match.span("value")
            merged = False
            for hit in prefix_hits:
                s = hit["_span"]
                if not (vspan[1] <= s[0] or vspan[0] >= s[1]):
                    hit["name"] = name
                    merged = True
            if merged:
                continue
            base = name.split(".")[-1].upper()
            findings.append(
                {
                    "path": path,
                    "line": number,
                    "kind": "name",
                    "vendor": "documented-name" if base in DOCUMENTED_NAMES else "convention-name",
                    "name": name,
                    "masked": mask(value),
                    "length": len(value),
                }
            )
        for hit in prefix_hits:
            hit.pop("_span", None)
            findings.append(hit)
    return findings


def _is_binary(chunk: bytes) -> bool:
    return b"\x00" in chunk


def iter_files(paths: List[str]) -> Iterator[str]:
    for root in paths:
        if os.path.isfile(root):
            yield root
            continue
        for current, dirs, files in os.walk(root, followlinks=False):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
            for name in sorted(files):
                full = os.path.join(current, name)
                if os.path.islink(full):
                    continue
                yield full


def scan_paths(paths: List[str], max_bytes: int = DEFAULT_MAX_BYTES) -> Tuple[List[Dict[str, object]], int, int]:
    findings: List[Dict[str, object]] = []
    scanned = 0
    skipped = 0
    for full in iter_files(paths):
        try:
            if os.path.getsize(full) > max_bytes:
                skipped += 1
                continue
            with open(full, "rb") as handle:
                data = handle.read()
        except OSError:
            skipped += 1
            continue
        if _is_binary(data[:2048]):
            skipped += 1
            continue
        scanned += 1
        findings.extend(scan_text(data.decode("utf-8", errors="replace"), full))
    return findings, scanned, skipped


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scan folders or files for AI provider keys. Prints masked results only. Offline.",
        epilog="Example: python3 tools/scan_for_ai_keys.py sample-data/sample-project",
    )
    parser.add_argument("paths", nargs="+", help="folders or files to scan")
    parser.add_argument("--json", action="store_true", help="print findings as JSON")
    parser.add_argument("--fail-on-find", action="store_true", help="exit with status 1 if anything is found")
    parser.add_argument("--max-mb", type=float, default=DEFAULT_MAX_BYTES / 1_000_000, help="skip files larger than this many MB")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    missing = [p for p in args.paths if not os.path.exists(p)]
    if missing:
        sys.stderr.write("Not found: %s\n" % ", ".join(missing))
        return 2
    findings, scanned, skipped = scan_paths(args.paths, int(args.max_mb * 1_000_000))
    if args.json:
        print(json.dumps({"scanned": scanned, "skipped": skipped, "findings": findings}, indent=2))
    else:
        for item in findings:
            print(
                "%s:%s  %s  %s  %s  %s"
                % (
                    item["path"],
                    item["line"],
                    item["kind"],
                    item["vendor"],
                    item["name"] or "-",
                    item["masked"],
                )
            )
        print("")
        print("Scanned %d files, skipped %d, found %d." % (scanned, skipped, len(findings)))
        if findings:
            print("Next: put each one in templates/key-register.csv, then follow playbook/key-rotation-playbook.md for any you do not control.")
        else:
            print("Nothing found by these patterns. That does not prove you are safe: check the places the scanner cannot read (check 04).")
    return 1 if (findings and args.fail_on_find) else 0


if __name__ == "__main__":
    sys.exit(main())
