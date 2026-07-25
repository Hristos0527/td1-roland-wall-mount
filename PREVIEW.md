# Előnézet — mi a feladat?

**Nyilvános link (mobil):**  
https://github.com/Hristos0527/td1-roland-wall-mount/blob/main/PREVIEW.md

---

## 1. Játék — két fali kar, nincs középső láb

A **keresztirányú rudakat** (felső + alsó) **fali karok** tartják. A középső Pipe C és lábak **nincsenek**.

![Játék pozíció](preview/20_use_case_playing.png)

---

## 2. Összecsukva — vendégágy kihúzható

Felhajtod a karokat a falhoz → **teljes padló szabad** → vendégágy kihúzása.

![Összecsukva vendégágy](preview/21_use_case_stowed_guest_bed.png)

---

## 3. Mit szerelsz a falra (2× konzol)

Nyomtass **két** konzolt: egy a **felső** keresztirányú rúdhoz, egy az **alsó**hoz.

![Két fali kar](preview/22_use_case_wall_arms_diagram.png)

---

## Nyomtatott alkatrész (referencia)

![Konzol a falon](preview/15_photoreal_bracket_wall.png)

---

## Mockup generálás (OpenAI DALL-E)

A `20`–`22` képek AI mockupok. Újragenerálás:

```bash
export OPENAI_API_KEY=sk-...   # GluX team secret → personal Cloud Environment
python3 scripts/generate_openai_mockups.py --quality hd
```

`OPENAI_API_KEY` dokumentáció: `linx-presentation-site` → `docs/TEAM_SECRETS.md`.  
Personal agent környezet: [Cloud Environment](https://cursor.com/dashboard/cloud-agents/environments/e/7e21c823-4e0d-48a2-a1b6-1094da13c477).

Összeszerelés: [README.md](README.md)
