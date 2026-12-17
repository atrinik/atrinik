#!/usr/bin/env python3
"""Check that every tracked JSON file parses and every relative Markdown link
points at a tracked file (and, for README anchors, at an existing heading)."""
import json
import re
import subprocess
import sys
from pathlib import Path

LINK = re.compile(r"\]\(([^)\s]+)\)")


def tracked():
    out = subprocess.run(["git", "ls-files", "-z"], check=True, capture_output=True).stdout
    return [Path(p) for p in out.decode().split("\0") if p]


def anchors(path):
    slugs = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            text = line.lstrip("#").strip().lower()
            slugs.add(re.sub(r"[^a-z0-9 _-]", "", text).replace(" ", "-"))
    return slugs


def main():
    files = tracked()
    names = {p.as_posix() for p in files}
    errors = []
    for path in files:
        if path.suffix == ".json":
            try:
                json.loads(path.read_text(encoding="utf-8"))
            except ValueError as error:
                errors.append(f"{path}: invalid JSON: {error}")
        if path.suffix != ".md":
            continue
        for target in LINK.findall(path.read_text(encoding="utf-8")):
            if re.match(r"[a-z][a-z0-9+.-]*:", target):
                continue
            file_part, _, anchor = target.partition("#")
            resolved = (path.parent / file_part).resolve().relative_to(Path.cwd().resolve()) if file_part else path
            if resolved.as_posix() not in names:
                errors.append(f"{path}: broken link {target}")
            elif anchor and resolved.suffix == ".md" and anchor not in anchors(resolved):
                errors.append(f"{path}: missing anchor {target}")
    for error in errors:
        print(error)
    print(f"Checked {len(files)} tracked files: {len(errors)} problem(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
