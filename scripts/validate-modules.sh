#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

ERRORS=0

echo
echo "=========================================="
echo " Linux Workstation - Module Validator"
echo "=========================================="
echo

find "$ROOT_DIR" -mindepth 1 -maxdepth 1 -type d | while read -r MODULE
do
    NAME=$(basename "$MODULE")

    # Skip infrastructure folders
    case "$NAME" in
        scripts|shared|.git)
            continue
            ;;
    esac

    echo "Checking: $NAME"

    REQUIRED_FILES=(
        "README.md"
        "module.toml"
        "install.sh"
        "packages.sh"
    )

    REQUIRED_DIRS=(
        "assets"
        "configs"
        "docs"
        "scripts"
        "templates"
    )

    FAILED=false

    for FILE in "${REQUIRED_FILES[@]}"
    do
        if [[ ! -f "$MODULE/$FILE" ]]; then
            echo "   ✗ Missing file: $FILE"
            FAILED=true
        fi
    done

    for DIR in "${REQUIRED_DIRS[@]}"
    do
        if [[ ! -d "$MODULE/$DIR" ]]; then
            echo "   ✗ Missing directory: $DIR"
            FAILED=true
        fi
    done

    if [[ "$FAILED" = false ]]; then
        echo "   ✓ OK"
    else
        ERRORS=$((ERRORS + 1))
    fi

    echo

done

if [[ "$ERRORS" -eq 0 ]]; then
    echo "=========================================="
    echo "All modules validated successfully."
    echo "=========================================="
    exit 0
else
    echo "=========================================="
    echo "$ERRORS module(s) failed validation."
    echo "=========================================="
    exit 1
fi
