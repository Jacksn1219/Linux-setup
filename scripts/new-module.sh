#!/usr/bin/env bash

set -euo pipefail

echo "=================================="
echo " Linux Workstation Module Generator"
echo "=================================="
echo

read -rp "Module name: " MODULE_NAME

if [[ -z "$MODULE_NAME" ]]; then
    echo "Module name cannot be empty."
    exit 1
fi

if [[ -d "$MODULE_NAME" ]]; then
    echo
    echo "Module '$MODULE_NAME' already exists."
    exit 1
fi

read -rp "Description: " DESCRIPTION

read -rp "Required module? (y/N): " REQUIRED

if [[ "$REQUIRED" =~ ^[Yy]$ ]]; then
    REQUIRED=true
else
    REQUIRED=false
fi

read -rp "Dependencies (comma separated, default: base): " DEPENDS

if [[ -z "$DEPENDS" ]]; then
    DEPENDS="base"
fi

echo
echo "Creating module..."

mkdir -p "$MODULE_NAME"/{
assets,
configs,
docs,
scripts,
templates
}

cp shared/templates/README.md "$MODULE_NAME"/README.md
cp shared/templates/install.sh "$MODULE_NAME"/install.sh
cp shared/templates/packages.sh "$MODULE_NAME"/packages.sh
cp shared/templates/module.toml "$MODULE_NAME"/module.toml

sed -i "s/{{MODULE_NAME}}/$MODULE_NAME/g" "$MODULE_NAME/module.toml"
sed -i "s/{{DESCRIPTION}}/$DESCRIPTION/g" "$MODULE_NAME/module.toml"
sed -i "s/{{REQUIRED}}/$REQUIRED/g" "$MODULE_NAME/module.toml"
sed -i "s/{{DEPENDS}}/$DEPENDS/g" "$MODULE_NAME/module.toml"

sed -i "s/{{MODULE_NAME}}/$MODULE_NAME/g" "$MODULE_NAME/README.md"

echo
echo "Module '$MODULE_NAME' created successfully."