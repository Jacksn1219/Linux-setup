#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TEMPLATE_DIR="$ROOT_DIR/shared/templates"

echo
echo "=========================================="
echo " Linux Workstation - Module Generator"
echo "=========================================="
echo

read -rp "Module name: " MODULE_NAME

# lowercase
MODULE_NAME=$(echo "$MODULE_NAME" | tr '[:upper:]' '[:lower:]')

# replace spaces with '-'
MODULE_NAME="${MODULE_NAME// /-}"

# validate
if [[ ! "$MODULE_NAME" =~ ^[a-z0-9-]+$ ]]; then
    echo
    echo "ERROR: Module name may only contain:"
    echo "  a-z"
    echo "  0-9"
    echo "  -"
    exit 1
fi

MODULE_PATH="$ROOT_DIR/$MODULE_NAME"

if [[ -d "$MODULE_PATH" ]]; then
    echo
    echo "ERROR: Module '$MODULE_NAME' already exists."
    exit 1
fi

read -rp "Description: " DESCRIPTION

read -rp "Required? (y/N): " REQUIRED_INPUT

if [[ "$REQUIRED_INPUT" =~ ^[Yy]$ ]]; then
    REQUIRED=true
else
    REQUIRED=false
fi

read -rp "Dependencies (comma separated) [base]: " DEP_INPUT

if [[ -z "$DEP_INPUT" ]]; then
    DEP_INPUT="base"
fi

# Convert dependency list into TOML array
DEPENDS=""

IFS=',' read -ra ITEMS <<< "$DEP_INPUT"

for ITEM in "${ITEMS[@]}"; do
    ITEM="$(echo "$ITEM" | xargs)"
    DEPENDS+="\"$ITEM\", "
done

DEPENDS="${DEPENDS%, }"

echo
echo "Creating module..."

mkdir -p \
"$MODULE_PATH"/assets \
"$MODULE_PATH"/configs \
"$MODULE_PATH"/docs \
"$MODULE_PATH"/scripts \
"$MODULE_PATH"/templates

for DIR in assets configs docs scripts templates; do
    touch "$MODULE_PATH/$DIR/.gitkeep"
done

echo " ✓ Directories"

cp "$TEMPLATE_DIR/README.md" "$MODULE_PATH/"
cp "$TEMPLATE_DIR/install.sh" "$MODULE_PATH/"
cp "$TEMPLATE_DIR/packages.sh" "$MODULE_PATH/"
cp "$TEMPLATE_DIR/module.toml" "$MODULE_PATH/"

echo " ✓ Templates"

sed -i "s/{{MODULE_NAME}}/$MODULE_NAME/g" "$MODULE_PATH/module.toml"
sed -i "s/{{DESCRIPTION}}/$DESCRIPTION/g" "$MODULE_PATH/module.toml"
sed -i "s/{{REQUIRED}}/$REQUIRED/g" "$MODULE_PATH/module.toml"
sed -i "s/{{DEPENDS}}/$DEPENDS/g" "$MODULE_PATH/module.toml"

sed -i "s/{{MODULE_NAME}}/$MODULE_NAME/g" "$MODULE_PATH/README.md"



echo " ✓ Placeholder replacement"

"$ROOT_DIR/scripts/validate-modules.sh"

echo
echo " ✓ Module structure validated"

echo
echo "Module successfully created!"
echo
echo "Location:"
echo "$MODULE_PATH"
