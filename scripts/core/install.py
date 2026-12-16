#!/usr/bin/env python3
from __future__ import annotations
import subprocess
from core.package_manager import install_packages

def install_modules(modules) -> None:
    for module in modules:
        print(f"\nInstalling module: {module.name}")

        install_packages(module.packages)

        if module.install_script:
            subprocess.run(
                ["bash", module.install_script],
                check=True,
            )