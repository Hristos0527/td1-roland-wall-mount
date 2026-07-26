# TD-1KV — Elegoo Centauri Carbon nyomtatási csomag

**Nyomtató:** Elegoo Centauri Carbon (256 × 256 × 256 mm)  
**Szoftver:** ElegooSlicer 1.5.x

## Mit nyomtass: **2 konzol**

A falra **két** felhajtható kar kell — egy a **felső** (cintányér) rúdhoz, egy az **alsó** (snare/tom) rúdhoz.  
Kick pad és pedálok továbbra is a **földön** maradnak; a fal konzolok csak a két horizontális rudat tartják.

| Darab | STL | Darab |
|-------|-----|-------|
| Fal lemez + kar + felső bilincsfél | `horizontal_wall_bracket_arm.stl` | **2×** |
| Alsó bilincsfél (cső köré) | `pipe_clamp_lower_half.stl` | **2×** |

**Nyisd meg:** `td1kv_complete_kit.3mf` — ezek mind benne vannak, több tányérra rendezve.

## Hogyan áll össze? (nem „egy tömör darab”)

A konzol **csőbilincs**: felül és alul két fél zárja körbe a Roland rudat, M5 csavarokkal.

```text
FAL ──[csukópánt]──[fal lemez]──[kar]──┐
                                        ├── Roland cső (25,4 mm)
                         [alsó fél] ────┘   (pipe_clamp_lower_half.stl)
```

1. **Falra** csavarozod a lemezt (csukópánttal a gerendára).
2. A **felső fél** már a karban van (`horizontal_wall_bracket_arm.stl`).
3. A **cső** a bilincsbe kerül.
4. Ráfűzöd az **alsó félét** (`pipe_clamp_lower_half.stl`), meghúzod az M5-öket.
5. Ugyanez a **második rúdnál** is — összesen **2 teljes konzol**.

A „tömör” megjelenés a slicerben normális: a kar ~24–30 mm vastag, **4 fal + 20% infill** — vékony szakaszokon majdnem minden fal/plastic, nem üreges doboz.

## Fájlok

| Fájl | Tartalom |
|------|----------|
| **`td1kv_complete_kit.3mf`** | 2× kar + 2× alsó bilincs (ajánlott) |
| **`gcode/td1kv_complete_kit_plate_*.gcode`** | Tányéronként előre szeletelve |
| `td1kv_multipart_reference.3mf` | Ha 3 részre bontva szeretnéd nyomtatni (6 STL) |

## Beállítások

| Beállítás | Érték |
|-----------|-------|
| Nyomtató | Elegoo Centauri Carbon 0.4 mm |
| Filament | Elegoo PLA+ |
| Profil | 0.20 mm Standard (4 fal, 20% infill) |
| Erősebb | `process_strength.json` (6 fal, 25%) — export előtt `PROCESS=.../process_strength.json` |

## Újragenerálás

```bash
./scripts/export-elegoo-td1kv.sh
```

## Fém (nem nyomtatott)

- **2×** csukópánt (~100 mm) + csavar fa gerendába
- **M5** csavarok a bilincsekhez (4 db / konzol)

## Megjegyzés

Egy konzol ~255 mm széles — **egy tányérra csak 1 fér**. A teljes készlethez **2–3 nyomtatás** kell (a slicer több tányérra bontja).
