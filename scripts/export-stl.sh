#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SCAD="$ROOT/openscad/horizontal_wall_bracket.scad"
OUT="$ROOT/stl"
mkdir -p "$OUT"
openscad -D 'part="one_piece"' -o "$OUT/horizontal_wall_bracket_arm.stl" "$SCAD"
openscad -D 'part="hinge_plate"' -o "$OUT/hinge_plate.stl" "$SCAD"
openscad -D 'part="arm_upper"' -o "$OUT/arm_clamp_upper.stl" "$SCAD"
openscad -D 'part="clamp_lower"' -o "$OUT/pipe_clamp_lower_half.stl" "$SCAD"
echo "Exported STLs to $OUT"
