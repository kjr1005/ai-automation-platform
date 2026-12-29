"""Keeps the layers in docs/ARCHITECTURE.md separate."""

import ast
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def imported_packages(source: str) -> set[str]:
    """Return the top-level package of every absolute import in some Python code."""
    packages: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            packages.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            packages.add(node.module.split(".")[0])
    return packages


# parametrize runs the test once per row, like a table-driven test in C++.
@pytest.mark.parametrize(
    ("package", "forbidden"),
    [
        ("core", {"childcare", "adapters", "config"}),
        ("childcare", {"adapters", "config"}),
        ("adapters", {"childcare", "config"}),
    ],
)
def test_layer_does_not_import_forbidden_packages(package: str, forbidden: set[str]) -> None:
    files = list((ROOT / package).rglob("*.py"))
    assert files, f"no Python files found in {package}"
    violations = {
        str(file.relative_to(ROOT)): found
        for file in files
        if (found := imported_packages(file.read_text()) & forbidden)
    }
    assert violations == {}


def test_import_scanner_finds_both_import_styles() -> None:
    source = "import childcare.models\nfrom adapters.email import send\n"
    assert imported_packages(source) == {"childcare", "adapters"}
