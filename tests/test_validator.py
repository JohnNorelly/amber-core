from pathlib import Path

from amber_core.validator import validate_repo


def test_validate_repo_com_readme(tmp_path: Path):
    (tmp_path / "README.md").write_text("# ok", encoding="utf-8")
    (tmp_path / ".gitignore").write_text("node_modules/", encoding="utf-8")
    (tmp_path / "LICENSE").write_text("MIT", encoding="utf-8")

    results = validate_repo(tmp_path)
    assert all(r.passed for r in results[:3])


def test_validate_repo_falha_sem_readme(tmp_path: Path):
    results = validate_repo(tmp_path)
    readme_check = next(r for r in results if r.name == "file:README.md")
    assert readme_check.passed is False
