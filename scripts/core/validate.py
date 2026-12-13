#!/usr/bin/env python3

from pathlib import Path
from core.discover import discover_modules

REQUIRED_FILES = (
    "README.md",
    "module.toml",
    "install.sh",
    "packages.sh",
)
REQUIRED_DIRECTORIES = (
    "assets",
    "configs",
    "docs",
    "scripts",
    "templates",
)

def validate_modules(root: Path) -> bool:
    success = True
    modules = discover_modules(root)
    names = set()

    for module in modules:
        print(f"Checking {module.name}")

        if module.name in names:
            print("  ERROR: Duplicate module name")
            success = False

        names.add(module.name)

        for file in REQUIRED_FILES:

            if not (module.path / file).exists():
                print(f"  Missing file: {file}")
                success = False

        for folder in REQUIRED_DIRECTORIES:

            if not (module.path / folder).exists():
                print(f"  Missing directory: {folder}")
                success = False

        for dependency in module.depends:
            if dependency not in names and dependency != module.name:
                # Dependency existence checked after scan
                pass
    all_modules = {m.name for m in modules}

    for module in modules:
        for dependency in module.depends:
            if dependency not in all_modules:
                print(
                    f"  {module.name}: Missing dependency '{dependency}'"
                )
                success = False
    return success


if __name__ == "__main__":
    ROOT = Path(__file__).resolve().parent.parent

    if validate_modules(ROOT):
        print("\nValidation successful.")
    else:
        print("\nValidation failed.")
