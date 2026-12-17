#!/usr/bin/env python3
"""Check that every tracked JSON file parses and that every relative Markdown
link points at a tracked file or directory and, when it names an anchor in a
Markdown file, at a heading there. Run from the repository root."""
import json
import re
import subprocess
import sys
from pathlib import PurePosixPath
from posixpath import normpath
from urllib.parse import unquote

# [text](target) or [text](<target>), with an optional "title", 'title' or (title).
INLINE = re.compile(r"\]\(\s*(<[^>]*>|[^)\s]+)(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)")
# [label]: target, but not a footnote ([^1]: text).
REFERENCE = re.compile(r"^\s{0,3}\[(?!\^)[^\]]+\]:\s*(<[^>]*>|\S+)", re.M)
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
CODE_SPAN = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)")


def tracked():
    out = subprocess.run(["git", "ls-files", "-z"], check=True, capture_output=True).stdout
    return [p for p in out.decode().split("\0") if p]


def prose(text, strip_spans=True):
    """The text outside fenced code blocks, and (by default) without inline
    code spans. A fence closes only with the same character, at least as long
    as it opened."""
    lines, fence = [], None
    for line in text.splitlines():
        match = FENCE.match(line)
        if fence is None and match:
            fence = match.group(1)
            continue
        if fence is not None:
            if match and match.group(1)[0] == fence[0] and len(match.group(1)) >= len(fence) \
                    and not line.strip()[len(match.group(1)):].strip():
                fence = None
            continue
        lines.append(CODE_SPAN.sub("", line) if strip_spans else line)
    return "\n".join(lines)


def anchors(text):
    """GitHub's heading anchors, with -1, -2 ... for repeated headings."""
    seen, slugs = {}, set()
    # GitHub keeps a code span's text in the anchor and drops the backticks.
    for line in prose(text, strip_spans=False).splitlines():
        match = re.match(r"^\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$", line)
        if not match:
            continue
        slug = re.sub(r"[^\w\- ]", "", match.group(1).lower()).replace(" ", "-")
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        slugs.add(slug if count == 0 else f"{slug}-{count}")
    return slugs


def main():
    files = tracked()
    names = set(files)
    directories = {str(parent) for f in files for parent in PurePosixPath(f).parents}
    texts = {}
    errors = []
    for path in files:
        if path.endswith(".json"):
            try:
                with open(path, encoding="utf-8") as handle:
                    json.load(handle)
            except ValueError as error:
                errors.append(f"{path}: invalid JSON: {error}")
        if not path.endswith(".md"):
            continue
        with open(path, encoding="utf-8") as handle:
            texts[path] = handle.read()
    for path, text in texts.items():
        body = prose(text)
        for target in INLINE.findall(body) + REFERENCE.findall(body):
            target = target.strip("<>")
            if re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", target):
                continue
            file_part, _, anchor = target.partition("#")
            file_part = unquote(file_part.partition("?")[0])
            if file_part.startswith("/"):
                resolved = normpath(file_part.lstrip("/"))
            elif file_part:
                resolved = normpath(str(PurePosixPath(path).parent / file_part))
            else:
                resolved = path
            if resolved.startswith("../") or resolved == "..":
                errors.append(f"{path}: link leaves the repository: {target}")
            elif resolved not in names and resolved.rstrip("/") not in directories:
                errors.append(f"{path}: broken link {target}")
            elif anchor and resolved in texts and unquote(anchor) not in anchors(texts[resolved]):
                errors.append(f"{path}: missing anchor {target}")
    for error in errors:
        print(error)
    print(f"Checked {len(files)} tracked files: {len(errors)} problem(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
