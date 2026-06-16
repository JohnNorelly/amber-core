"""CLI entry point."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from amber_core.validator import validate_repo


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="amber-core",
        description="Valida estrutura minima de repositorios - marca JNorelly (John Norelly).",
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Caminho do repositório (padrão: diretório atual)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = Path(args.path).resolve()
    results = validate_repo(root)

    passed = 0
    for result in results:
        icon = "✓" if result.passed else "✗"
        print(f"{icon} {result.name}: {result.message}")
        if result.passed:
            passed += 1

    total = len(results)
    print(f"\n{passed}/{total} verificações OK — {root}")

    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
