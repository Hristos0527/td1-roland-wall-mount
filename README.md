# Roland TD-1 — falra szerelhető horizontális konzol

> **Előnézet (a feladat):** [PREVIEW.md](PREVIEW.md)

## A feladat (röviden)

A **középső álló gerinc (Pipe C) és lábak** helyett **két felhajtható fali kar** tartja a **keresztirányú rudakat** (felső cintányér-cső, alsó snare/tom-cső).

- **Nincs láb** a szettnek → a padló a fal mellett **szabad**
- **Összecsukva** a karok a falhoz mennek → **vendégágy** kihúzható / befér a helyre

```text
GYÁRI:  Pipe A—B  + Pipe C álló gerinc + lábak a földön

ÚJ:     FAL |csukó|== felső rúd == cintányér
        FAL |csukó|== alsó rúd  == snare/tom
        (Pipe C kivehető — semmi nem áll a földön a vázban)
```

## Mit nyomtass (TD-1K, ~25,4 mm cső)

| Darab | Fájl | Darabszám |
|-------|------|-----------|
| Fal lemez + kar + bilincs | `hinge_plate.stl` + `arm_clamp_upper.stl` + `pipe_clamp_lower_half.stl` | **2×** (felső + alsó rúd) |
| Vagy egy darabban | `horizontal_wall_bracket_arm.stl` | **2×** |

30×30 cm asztal: befér (255 mm max).

## Elegoo Centauri Carbon (TD-1KV)

Előkészített 3MF és G-code a **2× konzol + 2× alsó bilincsfél** készlethez:

- [print/elegoo-centauri-carbon/td1kv/README.md](print/elegoo-centauri-carbon/td1kv/README.md)
- Nyisd meg: `td1kv_complete_kit.3mf` az ElegooSlicerben
- Újragenerálás: `./scripts/export-elegoo-td1kv.sh`

## Fém (nem nyomtatott)

- 2× erős csukópánt (~100 mm) + csavar **fa gerendába**
- M5 csavarok a bilincsekhez

## Összeszerelés

1. **Pipe C** és **Rubber foot** lábak **kivezetése**
2. Két horizontális cső (cintányér + snare/tom szint) a gyári Roland bilincsekkel összekötve — **középső függőleges cső nélkül**
3. **Felső rúd** → alsó fali kar bilincs
4. **Alsó rúd** → felső fali kar bilincs (magasság: ülve/állva + vendégágy magasság)
5. Kick pad + pedálok továbbra is a **földön** (nem része a fal vázának)
6. Játék után: karok **felhajtása** a falhoz → vendégágy

## Magasság vendégágyhoz

- Összecsukva a rudak a **fal mellett** vannak — a **teljes padló** szabad
- A karokat úgy szereld, hogy összecsukva **ne lógjanak** a vendégágy helyére (ált. ~35–45 cm magasság alá)

Részletes rajzok: [PREVIEW.md](PREVIEW.md)
