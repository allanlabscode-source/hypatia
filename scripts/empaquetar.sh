#!/usr/bin/env bash
# Genera dist/hypatia-<versión>.zip con lo que necesita el plugin instalado.
# Uso: scripts/empaquetar.sh [ref]   (por defecto HEAD: lo que no está en un commit no se incluye)
set -euo pipefail
cd "$(dirname "$0")/.."

ref=${1:-HEAD}
version=$(git show "$ref:.claude-plugin/plugin.json" | python3 -c 'import json, sys; print(json.load(sys.stdin)["version"])')
zip="dist/hypatia-$version.zip"

mkdir -p dist
git archive --format=zip -o "$zip" "$ref" .claude-plugin/plugin.json .claude-plugin/icon.png skills README.md CHANGELOG.md LICENSE
echo "$zip"
