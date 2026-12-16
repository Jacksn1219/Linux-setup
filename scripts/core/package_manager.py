#!/usr/bin/env python3
from __future__ import annotations

import subprocess
from collections import defaultdict
from core.models import Package

PACMAN_COMMAND = [
    "sudo",
    "pacman",
    "-S",
    "--needed",
    "--noconfirm",
]
AUR_COMMAND = [
    "yay",
    "-S",
    "--needed",
    "--noconfirm",
]
FLATPAK_COMMAND = [
    "flatpak",
    "install",
    "-y",
]

def install_packages(packages: list[Package]) -> None:
    grouped_packages = defaultdict(list)

    for package in packages:
        grouped_packages[package.manager].append(package.name)

    for manager, package_names in grouped_packages.items():
        if manager == "pacman":
            subprocess.run(
                PACMAN_COMMAND + package_names,
                check=True,
            )
        elif manager == "aur":
            subprocess.run(
                AUR_COMMAND + package_names,
                check=True,
            )
        elif manager == "flatpak":
            subprocess.run(
                FLATPAK_COMMAND + package_names,
                check=True,
            )
        else:
            raise ValueError(
                f"Unknown package manager '{manager}'."
            )
