#!/usr/bin/env python3

from __future__ import annotations

import re
import tomllib
from pathlib import Path

from core.models import Module, Package

PACKAGE_ARRAYS = {
    "PACMAN_PACKAGES": "pacman",
    "AUR_PACKAGES": "aur",
    "FLATPAK_PACKAGES": "flatpak",
}

def discover_modules(root: Path) -> list[Module]:
    """Discover every module in the repository."""
    modules: list[Module] = []

    for module_file in sorted(root.glob("*/module.toml")):
        data = _load_metadata(module_file)

        package_script = module_file.parent / data["package_script"]
        install_script = module_file.parent / data["install_script"]

        modules.append(
            Module(
                name=data["name"],
                description=data["description"],
                version=data["version"],
                required=data["required"],
                deprecated=data["deprecated"],
                depends=data["depends"],
                path=module_file.parent,
                package_script=package_script,
                install_script=install_script,
                packages=_load_packages(package_script),
            )
        )
    return modules


def _load_metadata(module_file: Path) -> dict:
    with module_file.open("rb") as f:
        return tomllib.load(f)

def _load_packages(package_script: Path) -> list[Package]:
    """Read packages.sh without executing it."""
    packages: list[Package] = []
    text = package_script.read_text(encoding="utf-8")

    for array_name, manager in PACKAGE_ARRAYS.items():
        pattern = rf"{array_name}\s*=\s*\((.*?)\)"
        match = re.search(pattern, text, re.DOTALL)

        if not match:
            continue

        for line in match.group(1).splitlines():
            package = line.split("#", 1)[0].strip()

            if not package:
                continue

            if package.startswith("#"):
                continue

            packages.append(
                Package(
                    manager=manager,
                    name=package,
                )
            )
    return packages


if __name__ == "__main__":
    ROOT = Path(__file__).resolve().parent.parent

    for module in discover_modules(ROOT):
        print(module)
