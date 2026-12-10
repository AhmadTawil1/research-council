import importlib
from pathlib import Path

ROOT = Path(__file__).parents[1]
PACKAGES = ["core", "tools", "council", "app", "eval", "research"]


def test_every_module_imports() -> None:
    for package in PACKAGES:
        for path in (ROOT / package).glob("*.py"):
            importlib.import_module(f"{package}.{path.stem}")
