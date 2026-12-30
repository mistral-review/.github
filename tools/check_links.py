#!/usr/bin/env python3
"""Read-only check of Markdown links and organization profile paths.

Standard library only, no network access. For every Markdown file in the
repository this verifies:

- relative link and image targets resolve to files that exist in the
  repository (fragments and query strings are ignored);
- absolute URLs that point back at this repository
  (``raw.githubusercontent.com/mistral-review/.github/<ref>/...`` and
  ``github.com/mistral-review/.github/blob/<ref>/...``) map to files that
  exist in the checkout;
- when ``profile/README.md`` exists, the organization profile rules hold:
  the file is non-empty and every image it references is committed under
  ``profile/`` and referenced with an absolute ``raw.githubusercontent.com``
  URL pinned to ``main`` (relative paths do not render reliably on the org
  page).

External http(s) links are not fetched: this check is offline. Fenced code
blocks are skipped. Exit code 0 when everything resolves, 1 otherwise.
"""

from __future__ import annotations

import os
import re
import sys
import urllib.parse

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORG_RAW_PREFIX = "https://raw.githubusercontent.com/mistral-review/.github/"
ORG_BLOB_PREFIX = "https://github.com/mistral-review/.github/blob/"
PROFILE_README = os.path.join(REPO_ROOT, "profile", "README.md")

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "dist", "build", "__pycache__"}

INLINE_LINK = re.compile(
    r"!?\[[^\]]*\]\(\s*(<[^>]+>|[^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\s*\)"
)
REF_DEF = re.compile(r"^\s{0,3}\[([^\]]+)\]:\s*(\S+)")
HTML_IMG = re.compile(r"<img[^>]*?\ssrc=\"([^\"]+)\"", re.IGNORECASE)
FENCE = re.compile(r"^\s*(```|~~~)")

EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "tel:")


def repo_relative(path: str) -> str:
    return os.path.relpath(path, REPO_ROOT)


def iter_markdown_files() -> list[str]:
    found = []
    for dirpath, dirnames, filenames in os.walk(REPO_ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            if name.lower().endswith((".md", ".markdown")):
                found.append(os.path.join(dirpath, name))
    return found


def content_lines(path: str) -> list[tuple[int, str]]:
    """Return (lineno, line) pairs outside fenced code blocks."""
    out = []
    in_fence = False
    with open(path, encoding="utf-8") as handle:
        for lineno, line in enumerate(handle, start=1):
            if FENCE.match(line):
                in_fence = not in_fence
                continue
            if not in_fence:
                out.append((lineno, line.rstrip("\n")))
    return out


def strip_ref(url: str, prefix: str) -> str | None:
    """Map an absolute URL of this repository to a repo-relative path.

    Supports the ``main`` ref, ``refs/heads/<branch>`` and single-segment
    refs. Returns None when the URL cannot be mapped.
    """
    if not url.startswith(prefix):
        return None
    rest = url[len(prefix):]
    if rest.startswith("main/"):
        return rest[len("main/"):]
    if rest.startswith("refs/heads/"):
        parts = rest.split("/", 3)
        return parts[3] if len(parts) == 4 else None
    parts = rest.split("/", 1)
    return parts[1] if len(parts) == 2 else None


def resolve_target(source_file: str, raw_target: str) -> tuple[str, str | None]:
    """Classify a link target.

    Returns (kind, repo_relative_path). kind is one of:
    "skip" (external, anchor-only, site-absolute), "relative",
    "repo-absolute", "escape" (leaves the repository), "unmappable".
    """
    target = raw_target.strip()
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    target = target.split("#", 1)[0].split("?", 1)[0]
    if not target:
        return "skip", None
    if target.startswith(ORG_RAW_PREFIX):
        path = strip_ref(target, ORG_RAW_PREFIX)
        return ("repo-absolute", path) if path else ("unmappable", None)
    if target.startswith(ORG_BLOB_PREFIX):
        path = strip_ref(target, ORG_BLOB_PREFIX)
        return ("repo-absolute", path) if path else ("unmappable", None)
    if target.startswith(EXTERNAL_PREFIXES) or target.startswith("/"):
        return "skip", None
    decoded = urllib.parse.unquote(target)
    resolved = os.path.normpath(os.path.join(os.path.dirname(source_file), decoded))
    if resolved != REPO_ROOT and not resolved.startswith(REPO_ROOT + os.sep):
        return "escape", decoded
    return "relative", os.path.relpath(resolved, REPO_ROOT)


def line_targets(line: str) -> list[str]:
    targets = [m.group(1) for m in INLINE_LINK.finditer(line)]
    targets += [m.group(1) for m in HTML_IMG.finditer(line)]
    for m in REF_DEF.finditer(line):
        if not m.group(1).startswith("^"):  # footnote definitions are not links
            targets.append(m.group(2))
    return targets


def check_file(path: str) -> list[str]:
    errors = []
    for lineno, line in content_lines(path):
        for raw in line_targets(line):
            kind, rel = resolve_target(path, raw)
            if kind == "skip":
                continue
            location = f"{repo_relative(path)}:{lineno}"
            if kind == "escape":
                errors.append(f"{location}: link escapes the repository: {raw}")
            elif kind == "unmappable" or rel is None:
                errors.append(f"{location}: cannot map URL to a repository path: {raw}")
            elif not os.path.exists(os.path.join(REPO_ROOT, rel)):
                errors.append(f"{location}: broken {kind} link: {raw} -> {rel}")
    return errors


def image_targets(path: str) -> list[tuple[int, str]]:
    """Markdown images and HTML <img> sources, outside fenced blocks."""
    out = []
    for lineno, line in content_lines(path):
        for m in INLINE_LINK.finditer(line):
            if m.group(0).startswith("!"):
                out.append((lineno, m.group(1)))
        for m in HTML_IMG.finditer(line):
            out.append((lineno, m.group(1)))
    return out


def check_profile() -> list[str]:
    if not os.path.isfile(PROFILE_README):
        print("note: profile/README.md absent on this ref; profile checks skipped")
        return []
    if os.path.getsize(PROFILE_README) == 0:
        return ["profile/README.md is empty"]
    errors = []
    for lineno, raw in image_targets(PROFILE_README):
        target = raw.strip().strip("<>")
        location = f"profile/README.md:{lineno}"
        if not target.startswith(ORG_RAW_PREFIX):
            errors.append(
                f"{location}: profile images must use an absolute raw.githubusercontent.com "
                f"URL of this repository pinned to main: {target}"
            )
            continue
        rest = target[len(ORG_RAW_PREFIX):].split("#", 1)[0].split("?", 1)[0]
        if not rest.startswith("main/"):
            errors.append(f"{location}: profile image URL must be pinned to main: {target}")
            continue
        rel = urllib.parse.unquote(rest[len("main/"):])
        if not rel.startswith("profile/"):
            errors.append(f"{location}: profile image must live under profile/: {target}")
        elif not os.path.exists(os.path.join(REPO_ROOT, rel)):
            errors.append(f"{location}: profile image missing in repository: {target}")
    return errors


def main() -> int:
    files = iter_markdown_files()
    if not files:
        print("error: no Markdown files found", file=sys.stderr)
        return 1
    errors = []
    for path in files:
        errors.extend(check_file(path))
    errors.extend(check_profile())
    if errors:
        print("Link check failed:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(
        f"OK: {len(files)} Markdown file(s) checked; "
        "all relative links and profile paths resolve."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
