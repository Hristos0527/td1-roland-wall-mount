# Roland TD-1 fal konzol — előnézet

## Hol nézed mobilon?

### Fotoreal 3D render + mockup (ezt nézd)

https://github.com/Hristos0527/td1-roland-wall-mount/blob/main/PREVIEW.md

**Közvetlen képek (nyilvános):**

| | Link |
|---|------|
| **Teljes dob 3D mockup** | https://github.com/Hristos0527/td1-roland-wall-mount/blob/main/preview/18_photoreal_full_kit_3d.png |
| **Konzol a falon** | https://github.com/Hristos0527/td1-roland-wall-mount/blob/main/preview/15_photoreal_bracket_wall.png |
| **3 nyomtatott alkatrész** | https://github.com/Hristos0527/td1-roland-wall-mount/blob/main/preview/16_photoreal_parts_hero.png |
| **Egy darabos bracket** | https://github.com/Hristos0527/td1-roland-wall-mount/blob/main/preview/17_photoreal_one_piece.png |

Repo: https://github.com/Hristos0527/td1-roland-wall-mount

---

## Fotoreal 3D render (Blender Cycles, STL-ből)

### Teljes dob mockup — TD-1K elrendezés
![3D teljes dob mockup](preview/18_photoreal_full_kit_3d.png)

### Konzol falra szerelve (nyomtatott alkatrészek)
![3D konzol fal](preview/15_photoreal_bracket_wall.png)

### 3 nyomtatandó STL darab
![3D alkatrészek](preview/16_photoreal_parts_hero.png)

### Egy darabos változat (255 mm)
![3D egy darab](preview/17_photoreal_one_piece.png)

---

## Modell összehasonlítás (K / KV / DMK)

![Összehasonlítás](preview/12_model_comparison.png)

| Modell | Rajz |
|--------|------|
| TD-1K | ![K](preview/09_model_td1k.png) |
| TD-1KV | ![KV](preview/10_model_td1kv.png) |
| TD-1DMK | ![DMK](preview/11_model_td1dmk.png) |

[Táblázat: MODELS.md](MODELS.md)

---

## Technikai rajzok (2D — nem fotoreal)

<details>
<summary>2D sémák (kattints)</summary>

![Játék](preview/01_side_playing.png)
![Felülnézet](preview/03_top_view.png)
![Nyomtató](preview/04_print_layout.png)

</details>

---

Összeszerelés: [README.md](README.md)

Újrarenderelés: `blender --background --python scripts/blender_photoreal_render.py -- --stl-dir stl --out-dir preview`
