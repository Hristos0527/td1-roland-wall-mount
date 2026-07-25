# Roland TD-1 modellek — fal konzol illeszkedés

| Modell | Állvány | Cső átmérő | Fal konzol | Megjegyzés |
|--------|---------|------------|------------|------------|
| **TD-1K** | Kompakt T-váz (Pipe A/B/C) | ~25,4 mm (1") | **1×** bracket | Pipe C + lábak eltávolítva; horizontális csőre bilincs |
| **TD-1KV** | T-váz + KD-9 kick a vázn | ~25,4 mm (1") | **1×** bracket (felső cső) | Kick pad továbbra is a vázn; pedálok földön |
| **TD-1DMK** | Négyoszlopos rack, ívelt csövek | ~**38,1 mm** (1½") | **2×** bracket | **Más bilincs méret!** Straight pipe L/R falra |

## TD-1K

- Csövek: Pipe A, B (horizontális kereszt), Pipe C (függőleges — **kivehető**)
- Alaprajz: ~800 × 700 mm
- Nyomtatott bilincs: alapértelmezett `PIPE_OD = 25.4` az SCAD-ben

## TD-1KV

- Ugyanaz mint K, plusz **KD-9 kick pad** a bal oldali vázn
- Alaprajz: ~1000 × 1200 mm (teljes setup)
- Fal konzol: csak a **felső horizontális cső** — a kick torony nem megy falra

## TD-1DMK

- **Négyoszlopos** állvány: 2 ívelt + straight L (hosszú) + straight R (rövid) + snare pipe
- Alaprajz: ~1200 × 1100 mm
- Cső **38,1 mm** — a jelenlegi 25 mm bilincs **nem illeszkedik**
- SCAD: állítsd `PIPE_OD = 38.1` és nyomtasd újra
- Ajánlott: **2 fal konzol** a hátsó horizontális csövekre (L és R szint)

## Mérés minden modell előtt

Mérj meg a cső külső átmérőjét 3 helyen. Ha eltér a táblázattól, módosítsd `openscad/horizontal_wall_bracket.scad` → `PIPE_OD`.
