#!/usr/bin/env python3
"""
find_dead_doc_links.py — scan a repo's markdown files for dead relative links.

Usage:
    find_dead_doc_links.py <repo-root>

Walks every *.md and *.mdx under <repo-root>, parses inline markdown links
and reference-style link definitions, and reports relative links whose
resolved target doesn't exist on disk.

Skips: http(s), mailto:, tel:, anchor-only (#section), absolute paths,
and links inside fenced code blocks. Stdlib only.

Output format:
    <source.md>:<line>: [link-text] -> <missing-target>

Exit code: 0 if no dead links, 1 if any found.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

MD_EXTENSIONS = {".md", ".mdx"}
SKIP_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "vendor",
    "dist",
    "build",
    "target",
    ".next",
    ".cache",
    "__pycache__",
}

INLINE_LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
REF_DEF_RE = re.compile(r"^\s*\[([^\]]+)\]:\s*(\S+)", re.MULTILINE)
FENCE_RE = re.compile(r"^(```|~~~)")


def iter_md_files(root: Path):
    for path in root.rglob("*"):
        if path.suffix.lower() not in MD_EXTENSIONS:
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def is_external_or_anchor(target: str) -> bool:
    if not target:
        return True
    lowered = target.lower()
    if lowered.startswith(("http://", "https://", "mailto:", "tel:", "ftp://")):
        return True
    if target.startswith("#"):
        return True
    if target.startswith("/"):
        return True
    return False


def strip_anchor(target: str) -> str:
    return target.split("#", 1)[0].split("?", 1)[0]


def find_links_in_file(path: Path):
    """Yield (line_number, link_text, raw_target) for each link."""
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return

    in_fence = False
    for lineno, line in enumerate(text.splitlines(), start=1):
        if FENCE_RE.match(line.strip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in INLINE_LINK_RE.finditer(line):
            yield lineno, match.group(1), match.group(2)

    for match in REF_DEF_RE.finditer(text):
        lineno = text[: match.start()].count("\n") + 1
        yield lineno, match.group(1), match.group(2)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: find_dead_doc_links.py <repo-root>", file=sys.stderr)
        return 2

    root = Path(sys.argv[1]).resolve()
    if not root.is_dir():
        print(f"Not a directory: {root}", file=sys.stderr)
        return 2

    dead_count = 0
    scanned = 0

    for md_path in iter_md_files(root):
        scanned += 1
        for lineno, text, target in find_links_in_file(md_path):
            if is_external_or_anchor(target):
                continue
            target_path = strip_anchor(target)
            if not target_path:
                continue
            resolved = (md_path.parent / target_path).resolve()
            if not resolved.exists():
                rel = md_path.relative_to(root)
                print(f"{rel}:{lineno}: [{text}] -> {target}")
                dead_count += 1

    print(
        f"\nScanned {scanned} markdown files. Dead links: {dead_count}.",
        file=sys.stderr,
    )
    return 1 if dead_count else 0


if __name__ == "__main__":
    sys.exit(main())
