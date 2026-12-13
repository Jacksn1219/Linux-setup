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
    print("\nInstaller not implemented yet.")

if __name__ == "__main__":
    main()
