#!/usr/bin/env bash

# ==========================================================
# Package definitions
# 
# This file is declarative.
# Do not add executable shell logic.
#
# Only define package arrays in this file.
# Do NOT execute commands or add installation logic.
#
# Supported package managers:
#   PACMAN_PACKAGES
#   AUR_PACKAGES
#   FLATPAK_PACKAGES
# ==========================================================

PACMAN_PACKAGES=(
    git           # Version control
    curl          # HTTP client

    # Network utilities
    wget          # Downloader
)

AUR_PACKAGES=(
)

FLATPAK_PACKAGES=(
)