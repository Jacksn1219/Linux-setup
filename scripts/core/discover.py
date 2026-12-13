#!/usr/bin/env python3

from __future__ import annotations

from pathlib import Path
import tomllib
from core.models import Module

def discover_modules(root: Path) -> list[Module]:
    """Discover every module in the repository."""
    modules: list[Module] = []

    for module_file in sorted(root.glob("*/module.toml")):
        with module_file.open("rb") as f:
            data = tomllib.load(f)
        modules.append(
            Module(
                name=data["name"],
                description=data["description"],
                version=data["version"],
                required=data["required"],
                deprecated=data["deprecated"],
                depends=data["depends"],
                path=module_file.parent,
            )
        )
    return modules


if __name__ == "__main__":
    ROOT = Path(__file__).resolve().parent.parent

    for module in discover_modules(ROOT):
        print(module)
