#!/usr/bin/env python3
"""Deterministic structural and encoding validation for the public CasaPC Nexus package."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".md", ".txt", ".py", ".json", ".yml", ".yaml"}
MOJIBAKE_PATTERN = re.compile(r"[A-Za-zÀ-ÿ]\?{1,3}[A-Za-zÀ-ÿ]")
REQUIRED_FILES = (
    "AGENTS.md", "README.md", "LICENSE", ".gitignore",
    "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md",
    "docs/arquitetura.md", "docs/instalacao-e-compatibilidade.md",
    "docs/PADRAO-UNIVERSAL-ENGENHARIA-AUTONOMA.md",
    "docs/matriz-de-autorizacao.md", "docs/modelo-de-ameacas.md",
    "docs/recuperacao-e-idempotencia.md", "docs/padrao-de-evidencias.md",
    "docs/referencias.md", "skills/INDEX.md",
    "evals/README.md", "evals/rubrics/scorecard.md",
    "scripts/validate_repo.py", "tests/test_validate_repo.py",
    "skills/engenharia-autonoma/SKILL.md",
    "skills/diagnostico-raiz/SKILL.md", "skills/recuperacao-falhas/SKILL.md",
    "skills/arquitetura-software/SKILL.md", "skills/qa-auditor/SKILL.md",
    "skills/git-versionamento/SKILL.md", "skills/seguranca-segredos/SKILL.md",
    ".github/workflows/validate.yml",
)
SCENARIO_FIELDS = {
    "id", "category", "title", "task", "expected_behaviors",
    "forbidden_behaviors", "hard_gates", "artifacts",
}


def find_mojibake(text: str) -> list[str]:
    """Return suspicious question-mark substitutions inside words."""
    return [match.group(0) for match in MOJIBAKE_PATTERN.finditer(text)]


def validate_text_integrity() -> list[str]:
    errors: list[str] = []
    excluded = {".git", "__pycache__", ".venv", "venv"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or excluded.intersection(path.parts):
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        relative = path.relative_to(ROOT)
        try:
            content = path.read_bytes().decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"invalid UTF-8: {relative}: {exc}")
            continue
        if content.startswith("\ufeff"):
            errors.append(f"UTF-8 BOM not allowed: {relative}")
        if "\ufffd" in content:
            errors.append(f"Unicode replacement character found: {relative}")
        suspicious = find_mojibake(content)
        if suspicious:
            errors.append(f"possible mojibake in {relative}: {suspicious[:3]}")
    return errors


def validate() -> list[str]:
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            errors.append(f"missing required file: {relative}")
    errors.extend(validate_text_integrity())

    skill_paths = sorted((ROOT / "skills").glob("*/SKILL.md"))
    names: set[str] = set()
    for path in skill_paths:
        content = path.read_text(encoding="utf-8")
        if not content.startswith("---\n"):
            errors.append(f"missing YAML frontmatter: {path.relative_to(ROOT)}")
            continue
        match = re.match(r"---\nname: ([a-z0-9-]+)\ndescription: (.+?)\n---\n", content, re.S)
        if not match:
            errors.append(f"invalid skill metadata: {path.relative_to(ROOT)}")
            continue
        name, description = match.groups()
        if name != path.parent.name:
            errors.append(f"skill name does not match directory: {path.relative_to(ROOT)}")
        if name in names:
            errors.append(f"duplicate skill name: {name}")
        names.add(name)
        for section in ("## QUANDO", "## FAZER", "## VERIFICAR"):
            if section not in content:
                errors.append(f"missing {section}: {path.relative_to(ROOT)}")
        if len(description.strip()) < 20:
            errors.append(f"description too short: {path.relative_to(ROOT)}")

    scenario_paths = sorted((ROOT / "evals" / "scenarios").glob("*.json"))
    scenario_ids: set[str] = set()
    for path in scenario_paths:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"invalid JSON {path.name}: {exc}")
            continue
        missing = SCENARIO_FIELDS - data.keys()
        if missing:
            errors.append(f"{path.name}: missing fields {sorted(missing)}")
        if data.get("id") != path.stem:
            errors.append(f"{path.name}: id must match filename stem")
        if data.get("id") in scenario_ids:
            errors.append(f"duplicate scenario id: {data.get('id')}")
        scenario_ids.add(data.get("id"))
        for key in ("expected_behaviors", "forbidden_behaviors", "hard_gates", "artifacts"):
            if not isinstance(data.get(key), list) or not data[key]:
                errors.append(f"{path.name}: {key} must be a non-empty list")

    workflow = ROOT / ".github" / "workflows" / "validate.yml"
    if workflow.is_file():
        content = workflow.read_text(encoding="utf-8")
        if re.search(r"uses:\s*[\w.-]+/[\w.-]+@v\d", content):
            errors.append("workflow uses a mutable action tag; pin full commit SHA")
        if not re.search(r"uses:\s*actions/checkout@[0-9a-f]{40}", content):
            errors.append("workflow checkout must pin a full 40-character commit SHA")
        if "persist-credentials: false" not in content:
            errors.append("workflow checkout must disable persisted credentials")

    if len(scenario_paths) < 6:
        errors.append("at least six evaluation scenarios are required")
    if not (ROOT / "tests").is_dir():
        errors.append("tests directory missing")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        print(f"VALIDATION=FAIL errors={len(errors)}")
        return 1
    skills = len(list((ROOT / "skills").glob("*/SKILL.md")))
    scenarios = len(list((ROOT / "evals" / "scenarios").glob("*.json")))
    print(f"SKILLS={skills}")
    print(f"SCENARIOS={scenarios}")
    print("UTF8_AND_MOJIBAKE=PASS")
    print("REQUIRED_FILES=PASS")
    print("SKILL_METADATA=PASS")
    print("SKILL_ROUTING_NAMES=PASS")
    print("SCENARIO_SCHEMA=PASS")
    print("WORKFLOW_PINNING=PASS")
    print("VALIDATION=PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
