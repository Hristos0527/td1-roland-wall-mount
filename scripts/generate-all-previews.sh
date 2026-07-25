#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$ROOT/scripts/generate_preview.py"
python3 "$ROOT/scripts/render_stl.py"
echo "All previews in $ROOT/preview"
