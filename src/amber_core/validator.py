"""Regras de validação para repositórios de portfólio."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

REQUIRED_FILES = ("README.md", ".gitignore", "LICENSE")
RECOMMENDED_DIRS = ("src", "tests", "docs")


@dataclass
class CheckResult:
    name: str
    passed: bool
    message: str


def check_required_files(root: Path) -> list[CheckResult]:
    results: list[CheckResult] = []
    for filename in REQUIRED_FILES:
        path = root / filename
        results.append(
            CheckResult(
                name=f"file:{filename}",
                passed=path.is_file(),
                message="ok" if path.is_file() else f"Arquivo ausente: {filename}",
            )
        )
    return results


def check_recommended_dirs(root: Path) -> list[CheckResult]:
    results: list[CheckResult] = []
    for dirname in RECOMMENDED_DIRS:
        path = root / dirname
        results.append(
            CheckResult(
                name=f"dir:{dirname}",
                passed=path.is_dir(),
                message="ok" if path.is_dir() else f"Pasta recomendada ausente: {dirname}/",
            )
        )
    return results


def validate_repo(root: Path) -> list[CheckResult]:
    if not root.is_dir():
        return [CheckResult("root", False, f"Caminho inválido: {root}")]

    return check_required_files(root) + check_recommended_dirs(root)
