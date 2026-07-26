#!/usr/bin/env bash
# Generate ElegooSlicer-ready 3MF and G-code for TD-1KV on Centauri Carbon.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
STL="$ROOT/stl"
OUT="$ROOT/print/elegoo-centauri-carbon/td1kv"
SLICER="/Applications/ElegooSlicer.app/Contents/MacOS/ElegooSlicer"
BASE="$HOME/Library/Application Support/ElegooSlicer/system/Elegoo"

MACHINE="$BASE/machine/ECC/Elegoo Centauri Carbon 0.4 nozzle.json"
PROCESS="${PROCESS:-$OUT/process_standard.json}"
FILAMENT="$BASE/filament/ECC/Elegoo PLA+ @ECC.json"
SETTINGS="$MACHINE;$PROCESS"

mkdir -p "$OUT/gcode"

if [[ ! -x "$SLICER" ]]; then
  echo "ElegooSlicer not found at $SLICER" >&2
  exit 1
fi

common_args=(
  --load-settings "$SETTINGS"
  --load-filaments "$FILAMENT"
  --arrange 1
  --orient 1
)

echo "Exporting complete TD-1KV kit (2 konzol + 2 alsó bilincsfél)..."
"$SLICER" "${common_args[@]}" \
  --export-3mf "$OUT/td1kv_complete_kit.3mf" \
  "$STL/horizontal_wall_bracket_arm.stl" \
  "$STL/horizontal_wall_bracket_arm.stl" \
  "$STL/pipe_clamp_lower_half.stl" \
  "$STL/pipe_clamp_lower_half.stl"

echo "Slicing all plates..."
"$SLICER" "${common_args[@]}" \
  --slice 0 \
  --outputdir "$OUT/gcode" \
  "$STL/horizontal_wall_bracket_arm.stl" \
  "$STL/horizontal_wall_bracket_arm.stl" \
  "$STL/pipe_clamp_lower_half.stl" \
  "$STL/pipe_clamp_lower_half.stl"

for plate in "$OUT/gcode"/plate_*.gcode; do
  [[ -f "$plate" ]] || continue
  num="${plate##*plate_}"
  num="${num%.gcode}"
  mv -f "$plate" "$OUT/gcode/td1kv_complete_kit_plate_${num}.gcode"
done

echo "Exporting multipart reference (3 részre bontva, 2 készlet)..."
"$SLICER" "${common_args[@]}" \
  --export-3mf "$OUT/td1kv_multipart_reference.3mf" \
  "$STL/hinge_plate.stl" "$STL/hinge_plate.stl" \
  "$STL/arm_clamp_upper.stl" "$STL/arm_clamp_upper.stl" \
  "$STL/pipe_clamp_lower_half.stl" "$STL/pipe_clamp_lower_half.stl"

echo "Done. Files in $OUT"
