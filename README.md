# Roland TD-1 — falra szerelhető horizontális konzol

> **Előnézet (képek mobilon):** nyisd meg a [PREVIEW.md](PREVIEW.md) fájlt — **ne** az `preview/index.html`-t (GitHub nem futtatja).

3D nyomtatható **felhajtható fal konzol** a Roland TD-1 (TD-1K) dobfelszereléshez.

**Koncepció:** a keresztirányú (horizontális) csövek **közvetlenül a falról** indulnak. **Nincs álló, földön álló középső gerinc** (Pipe C lábak nélkül).

## Mi változik a gyári állványhoz képest?

```text
GYÁRI (Pipe C álló gerinc):
        Pipe A ---- Pipe B
              |
            Pipe C
              |
           [láb]

ÚJ (fal konzol):
  Fal |csukó|==== Pipe B/A ==== ... pads/cymbals
       (felhajtható, nincs függőleges láb)
```

- A **Pipe C** kivehető, vagy rövid **csatlakozó darabként** marad (10–15 cm), csak a Roland T-csatlakozó miatt — **nem ér a földet**.
- A **kick** és **hi-hat pedál** továbbra is a földön van.

## Nyomtatási fájlok

| Fájl | Darab | Méret (mm) | 30×30 cm asztal |
|------|-------|------------|-----------------|
| `stl/horizontal_wall_bracket_arm.stl` | 1 | 255 × 96 × 24 | egy darabban, befér |
| `stl/hinge_plate.stl` | 1 | 100 × 72 × 6 | ajánlott (lapra) |
| `stl/arm_clamp_upper.stl` | 1 | 255 × 54 × 24 | ajánlott (állítva) |
| `stl/pipe_clamp_lower_half.stl` | 1 | 24 × 48 × 24 | bilincs alsó fél |

**30×30 cm (300×300 mm) asztal:** minden fájl befér ~45 mm margóval.

### Ajánlott nyomtatás 300×300 mm-en

**Opció A — egy darab (egyszerűbb):**
- Fájl: `horizontal_wall_bracket_arm.stl`
- Orientáció: fal lemez az asztalon (Z = 24 mm magasság)
- Becsült idő: ~3–5 h (függ a sebességtől)

**Opció B — két darab (erősebb kar, ajánlott):**
1. `hinge_plate.stl` — laposan az asztalon
2. `arm_clamp_upper.stl` — **forgasd a slicerben 90°**, hogy a 255 mm-es kar **függőlegesen** (Z tengely) álljon → jobb rétegirány a húzóterheléshez
3. Összeszerelés: 2× M5×25 csavar + anya a lemez jobb szélén (előre furva furak)

Mindkét opcióhoz: `pipe_clamp_lower_half.stl` (1 db, laposan).


## Szükséges fém alkatrészek (nem nyomtatott)

| Alkatrész | Mennyiség | Megjegyzés |
|-----------|-----------|------------|
| Erős ajtócsukópánt (~100 mm) | 1–2 | Ne nyomtasd! |
| Fal lemez (acél/alu 3 mm) | 1–2 | Opcionális: a nyomtatott lemez helyett |
| Fa csavar gerendába | 4–6 | Min. 5×60 mm |
| M5×30 csavar + M5 anya | 4–8 | Bilincsek |
| M6 csavar | 4 | Csukópánt a fal lemezhez |

## Nyomtatási beállítások

- **Anyag:** PETG vagy ASA (PLA csak prototípusra)
- **Infill:** 50–60 %, grid vagy gyroid
- **Peremek:** 4–5
- **Orientáció:** fal lemez a nyomtatóasztalon (Z = fal vastagsága)

## Összeszerelés (TD-1K)

1. **Mérés:** ellenőrizd a cső külső átmérőjét (TD-1K: ~25,4 mm / 1"). Ha szor: `PIPE_CLEARANCE` növelése az SCAD-ben.
2. **Fal:** csukópánt **fa tartógerendába** (2×4), ne csak gipszkartonba.
3. **Magasság:** a horizontális cső kb. 95–110 cm magasságban (ülés/állás szerint).
4. **Cső kiválasztása:** a fal melletti **horizontális csőre** (Pipe A vagy B) bilincseld a konzolt.
5. **Pipe C eltávolítása:** vedd ki a függőleges Pipe C-t és a lábakat (`Rubber foot`). A Pipe A/B csatlakozást Roland bilinccsel oldd meg:
   - **A)** rövid Pipe C darab vízszintesen, csak T-csatlakozóként, vagy
   - **B)** minden elem egy horizontális csőre kerül (Pipe B), a másik horizontális cső opcionális.
6. **Kábelek:** a speciális kábel a csövekben fut — hagyj **10–15 cm lankadást** felhajtáskor.
7. **Felhajtás:** a csukópánt tengelye függőleges; a rack a fal mellé fordul. Játék előtt **reteszeld** (M5 gombcsavar a kar végén).

## Opcionális: második konzol

Ha a alsó horizontális csövek (Pipe D / E) is ingadoznak, nyomtass **második párost** ~40–50 cm-rel lejjebb ugyanarra a falra.

## Paraméterek módosítása

Szerkeszd `openscad/horizontal_wall_bracket.scad`, majd:

```bash
openscad -D 'part="one_piece"' -o stl/horizontal_wall_bracket_arm.stl openscad/horizontal_wall_bracket.scad
openscad -D 'part="hinge_plate"' -o stl/hinge_plate.stl openscad/horizontal_wall_bracket.scad
openscad -D 'part="arm_upper"' -o stl/arm_clamp_upper.stl openscad/horizontal_wall_bracket.scad
openscad -D 'part="clamp_lower"' -o stl/pipe_clamp_lower_half.stl openscad/horizontal_wall_bracket.scad
```

| Változó | Alapérték | Jelentés |
|---------|-----------|----------|
| `PIPE_OD` | 25.4 | Cső külső átmérő (mm) |
| `PIPE_CLEARANCE` | 0.35 | Bilincs lankadás |
| `ARM_LENGTH` | 130 | Kar hossz (max ~190 egy darabban 300 mm asztalon) |
| `HINGE_PLATE_W/H` | 100 / 72 | Csukópánt lemez méret |

## Biztonság

- Teljes felső rack ~8–12 kg — **fém csukópánt + gerenda** kötelező.
- Gyerekek: felhajtott állapotban reteszeld; ne hagyj instabil konfigurációt.
- Első terhelés teszt üres rackkel, majd teljes felszereléssel.

## Licenc

Egyedi tervezés — szabad felhasználás saját célra.
