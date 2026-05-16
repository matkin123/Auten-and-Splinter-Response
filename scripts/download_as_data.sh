#!/usr/bin/env bash
# Pulls the Auten & Splinter (2024) replication file via the johniselin-econ mirror.
# Target: data/raw/AutenSplinter-IncomeIneq.xlsx (~56 MB)
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TARGET_DIR="$REPO_ROOT/data/raw"
mkdir -p "$TARGET_DIR"

if [[ -f "$TARGET_DIR/AutenSplinter-IncomeIneq.xlsx" ]]; then
    echo "✓ AutenSplinter-IncomeIneq.xlsx already present in $TARGET_DIR"
    exit 0
fi

echo "Cloning johniselin-econ/evasion_inequality (shallow)..."
TMP="$(mktemp -d)"
git clone --depth 1 https://github.com/johniselin-econ/evasion_inequality.git "$TMP"

if [[ -f "$TMP/data/raw/AutenSplinter-IncomeIneq.xlsx" ]]; then
    cp "$TMP/data/raw/AutenSplinter-IncomeIneq.xlsx" "$TARGET_DIR/"
    echo "✓ Copied AutenSplinter-IncomeIneq.xlsx into $TARGET_DIR/"
else
    echo "✗ File not found at expected path inside the clone."
    echo "  Check the layout of https://github.com/johniselin-econ/evasion_inequality"
    exit 1
fi

rm -rf "$TMP"
echo "Done."
