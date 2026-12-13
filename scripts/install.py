#!/usr/bin/env python3

from pathlib import Path
from core.discover import discover_modules
from core.validate import validate_modules

def main():
    root = Path(__file__).resolve().parent.parent

    print("\n===================================")
    print(" Linux Workstation Installer")
    print("===================================\n")

    modules = discover_modules(root)
    print(f"Discovered {len(modules)} modules\n")

    for module in modules:
        print(f"• {module.name}")
    
    print()
    if not validate_modules(root):
        print("\nValidation failed.")
        return
    print("\nValidation successful.")

    package_count = sum(len(module.packages) for module in modules)
    print(f"\nLoaded {package_count} packages\n")

    for module in modules:
        print(module.name)

        current_manager = None
        for package in module.packages:

            if package.manager != current_manager:
                current_manager = package.manager
                print(f"  {current_manager}")
            print(f"    • {package.name}\n")

if __name__ == "__main__":
    main()
