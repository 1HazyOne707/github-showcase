"""Validate the GitHub Showcase dashboard data and JavaScript source."""
from __future__ import annotations

import json
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


class DashboardHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.inline_script_count = 0
        self.script_sources: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "script":
            source = dict(attrs).get("src")
            if source is None:
                self.inline_script_count += 1
            else:
                self.script_sources.append(source)


def load_json(relative_path: str) -> Any:
    try:
        return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Invalid JSON in {relative_path}: {exc}") from exc


def validate_project_graph(data: Any, source: str) -> None:
    if not isinstance(data, dict):
        raise ValueError(f"{source}: root must be an object")
    project = data.get("project")
    if not isinstance(project, dict) or not all(
        isinstance(project.get(key), str) and project[key].strip()
        for key in ("id", "name")
    ):
        raise ValueError(f"{source}: project requires non-empty string id and name")
    modules, relationships = data.get("modules"), data.get("relationships")
    if not isinstance(modules, list) or not isinstance(relationships, list):
        raise ValueError(f"{source}: modules and relationships must be arrays")

    identifiers = {project["id"]}
    for index, module in enumerate(modules):
        if not isinstance(module, dict) or not all(
            isinstance(module.get(key), str) and module[key].strip()
            for key in ("id", "name", "type")
        ):
            raise ValueError(f"{source}: modules[{index}] requires id, name, and type")
        if module["id"] in identifiers:
            raise ValueError(f"{source}: duplicate node id {module['id']!r}")
        identifiers.add(module["id"])

    for index, relationship in enumerate(relationships):
        if not isinstance(relationship, dict):
            raise ValueError(f"{source}: relationships[{index}] must be an object")
        start, end, relation_type = (
            relationship.get("from"), relationship.get("to"), relationship.get("type")
        )
        if (
            not isinstance(start, str)
            or not isinstance(end, str)
            or start not in identifiers
            or end not in identifiers
        ):
            raise ValueError(f"{source}: relationships[{index}] references an unknown node")
        if not isinstance(relation_type, str) or not relation_type.strip():
            raise ValueError(f"{source}: relationships[{index}] requires a type")
    print(f"PASS {source}: {len(modules)} modules, {len(relationships)} relationships")


def validate_dashboard_javascript() -> None:
    parser = DashboardHTMLParser()
    parser.feed((ROOT / "docs/index.html").read_text(encoding="utf-8"))
    parser.close()

    if parser.inline_script_count:
        raise ValueError(
            f"docs/index.html: expected external JavaScript, found "
            f"{parser.inline_script_count} inline script(s)"
        )
    if parser.script_sources.count("./dashboard.js") != 1:
        raise ValueError("docs/index.html: expected exactly one ./dashboard.js reference")

    script_path = ROOT / "docs/dashboard.js"
    if not script_path.is_file():
        raise ValueError("docs/dashboard.js is missing")
    result = subprocess.run(
        ["node", "--check", str(script_path)],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip()
        raise ValueError(f"docs/dashboard.js: JavaScript syntax check failed:\n{detail}")
    print("PASS docs/dashboard.js: JavaScript syntax")


def main() -> int:
    try:
        for path in ("docs/data/github-showcase.json", "ontology/models/github-showcase.json"):
            validate_project_graph(load_json(path), path)
        for path in ("docs/data/ontology.json", "ontology/schemas/core.json"):
            schema = load_json(path)
            if not isinstance(schema, dict) or not isinstance(schema.get("nodes"), dict) or not isinstance(schema.get("edges"), dict):
                raise ValueError(f"{path}: expected object-valued nodes and edges")
            print(f"PASS {path}: ontology JSON structure")
        validate_dashboard_javascript()
    except (OSError, ValueError) as exc:
        print(f"FAIL dashboard validation: {exc}", file=sys.stderr)
        return 1
    print("PASS dashboard validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
