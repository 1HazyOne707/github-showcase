#!/usr/bin/env python3
"""Extract a versioned release section from CHANGELOG.md."""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

PRE_RELEASE_IDENTIFIER = (
    r"(?:0|[1-9][0-9]*|[0-9A-Za-z-]*[A-Za-z-][0-9A-Za-z-]*)"
)
SEMVER_PATTERN = re.compile(
    r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    rf"(?:-{PRE_RELEASE_IDENTIFIER}(?:\.{PRE_RELEASE_IDENTIFIER})*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$"
)


class ReleaseNotesError(ValueError):
    """Raised when the changelog has no valid notes for a release tag."""


def extract_release_notes(changelog: str, version: str) -> str:
    if not SEMVER_PATTERN.fullmatch(version):
        raise ReleaseNotesError(f"{version!r} is not a valid Semantic Version")

    heading_pattern = re.compile(
        rf"^## \[{re.escape(version)}\] - (\d{{4}}-\d{{2}}-\d{{2}})\s*$"
    )
    lines = changelog.splitlines()
    matches = [index for index, line in enumerate(lines) if heading_pattern.fullmatch(line)]
    if not matches:
        raise ReleaseNotesError(
            f"CHANGELOG.md has no '## [{version}] - YYYY-MM-DD' release section"
        )
    if len(matches) != 1:
        raise ReleaseNotesError(f"CHANGELOG.md contains duplicate sections for {version}")

    start = matches[0]
    date_text = heading_pattern.fullmatch(lines[start]).group(1)
    try:
        date.fromisoformat(date_text)
    except ValueError as exc:
        raise ReleaseNotesError(f"Invalid release date {date_text!r}") from exc

    end = len(lines)
    for index in range(start + 1, len(lines)):
        if re.match(r"^##\s+", lines[index]):
            end = index
            break

    notes = "\n".join(lines[start + 1 : end]).strip()
    if not notes:
        raise ReleaseNotesError(f"Release section {version} is empty")
    return notes


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="Semantic version without the leading v")
    parser.add_argument("--changelog", type=Path, default=Path("CHANGELOG.md"))
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        changelog = args.changelog.read_text(encoding="utf-8")
        notes = extract_release_notes(changelog, args.version)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(notes + "\n", encoding="utf-8")
    except (OSError, ReleaseNotesError) as exc:
        print(f"Release preparation failed: {exc}", file=sys.stderr)
        return 1

    print(f"Extracted release notes for {args.version} to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
