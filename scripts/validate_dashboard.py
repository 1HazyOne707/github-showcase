"""Validate the GitHub Showcase dashboard data and inline JavaScript."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


class InlineScriptParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.scripts: list[str] = []
        self.parts: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "script" and "src" not in dict(attrs):
            if self.parts is not None:
                raise ValueError("Nested inline script element")
            self.parts = []

    def handle_data(self, data: str) -> None:
        if self.parts is not None:
            self.parts.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "script" and self.parts is not None:
            self.scripts.append("".join(self.parts))
            self.parts = None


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


def validate_inline_javascript() -> None:
    parser = InlineScriptParser()
    parser.feed((ROOT / "docs/index.html").read_text(encoding="utf-8"))
    parser.close()
    if len(parser.scripts) != 1:
        raise ValueError(f"docs/index.html: expected one inline script, found {len(parser.scripts)}")

    with tempfile.NamedTemporaryFile(mode="w", suffix=".js", encoding="utf-8") as source:
        source.write(parser.scripts[0])
        source.flush()
        result = subprocess.run(
            ["node", "--check", source.name], check=False, capture_output=True, text=True
        )
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip()
        raise ValueError(f"docs/index.html: JavaScript syntax check failed:\n{detail}")
    print("PASS docs/index.html: inline JavaScript syntax")


def main() -> int:
    try:
        for path in ("docs/data/github-showcase.json", "ontology/models/github-showcase.json"):
            validate_project_graph(load_json(path), path)
        for path in ("docs/data/ontology.json", "ontology/schemas/core.json"):
            schema = load_json(path)
            if not isinstance(schema, dict) or not isinstance(schema.get("nodes"), dict) or not isinstance(schema.get("edges"), dict):
                raise ValueError(f"{path}: expected object-valued nodes and edges")
            print(f"PASS {path}: ontology JSON structure")
        validate_inline_javascript()
    except (OSError, ValueError) as exc:
        print(f"FAIL dashboard validation: {exc}", file=sys.stderr)
        return 1
    print("PASS dashboard validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
