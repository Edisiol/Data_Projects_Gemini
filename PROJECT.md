# Miraka Carousel Generator — Detajet e projektit

Aplikacion Streamlit që merr një **temë**, kërkon nga **Gemini** përmbajtjen e një carousel-i në shqip, dhe e vizaton si **PNG 2160×2700** (4:5) në stilin Miraka Automation (dizajni referencë: `image3.png`).

## 1. Ku ndodhet gjithçka

| Çfarë | Vlera |
|---|---|
| Repo (GitHub) | https://github.com/Edisiol/Data_Projects_Gemini |
| Clone URL | `https://github.com/Edisiol/Data_Projects_Gemini.git` |
| Dega e punës | `claude/build-carousel-app-eViF7` |
| Dega kryesore | `main` (nuk përmban ende carousel app-in) |
| Commit kryesor | `0a5d2fc` — "Build Miraka Automation carousel generator" |

Hapi i dytë: nëse ke nevojë të bashkosh në `main`, hap një Pull Request nga `claude/build-carousel-app-eViF7` → `main`.

## 2. Struktura e skedarëve

```
Data_Projects_Gemini/
├── app.py            # UI Streamlit + thirrja te Gemini (prompt, parsing JSON)
├── carousel.py       # Renderer PIL: vizaton PNG-në (header, kartela, footer, CTA)
├── requirements.txt  # streamlit, google-generativeai, Pillow
├── assets/           # image1.png (logo) dhe image2.jpeg (foto profili) — SHIH §4
├── output/           # PNG-të e gjeneruara (në .gitignore)
├── PROJECT.md        # ky file
├── CLAUDE.md         # udhëzime të shkurtra që Claude Code i lexon automatikisht
└── .devcontainer/    # konfigurimi i Dev Container
```

## 3. Si ta nisësh lokalisht

```bash
git clone https://github.com/Edisiol/Data_Projects_Gemini.git
cd Data_Projects_Gemini
git checkout claude/build-carousel-app-eViF7
pip install -r requirements.txt
export GOOGLE_API_KEY="çelësi_yt_gemini"      # Windows PowerShell: $env:GOOGLE_API_KEY="..."
streamlit run app.py
```

Pastaj hap `http://localhost:8501`. Fut temën, zgjidh 3–5 këshilla, kliko **Gjenero carousel**, shkarko PNG-në.

> `localhost:8501` funksionon vetëm në kompjuterin ku xhiron Streamlit. Sandboxi cloud i Claude Code nuk është i arritshëm nga shfletuesi yt.

## 4. Asetet (image1 dhe image2) — gjë që mungon ende

Skedarët **nuk janë në repo**. Duhet t'i vendosësh vetë në `assets/`:

- `assets/image1.png` — logoja Miraka (M-ja teal). Rruga është e deklaruar si `LOGO_PATH` te `carousel.py`, por **nuk vizatohet ende** në dizajn.
- `assets/image2.jpeg` — foto profili. Përdoret si avatar rrethor në footer; nëse mungon, del një rreth teal placeholder.
- `image3.png` është vetëm referenca e dizajnit; nuk ngarkohet nga kodi.

## 5. Si funksionon

1. `app.py` → `generate_content(topic, n)` dërgon `PROMPT_TEMPLATE` te Gemini (`gemini-1.5-flash`) dhe pret **vetëm JSON** me `topic_label`, `title`, `subtitle`, `tips[]` (secili me `category`, `title`, `description`, `result`).
2. `_extract_json()` nxjerr objektin JSON nga përgjigjja.
3. `carousel.render(content, out_path)` vizaton: sfond me pika + vijë gradient lart → header me badge → kartela të numëruara me ngjyra të ndryshme (`ACCENTS`) → footer me avatar, handle dhe buton CTA.
4. PNG ruhet te `output/<slug>.png` dhe shfaqet/shkarkohet nga UI.

Pika ku ndryshon dizajnin: konstantat në krye të `carousel.py` (`ACCENTS`, ngjyrat, `MARGIN`, madhësia e canvas-it) dhe funksionet `_draw_header`, `_draw_card`, `_draw_footer`.

## 6. Probleme të njohura / hapa të radhës

- **Çelësi API:** `app.py` ka një çelës Gemini të shkruar si vlerë default në kod. Çelësi është i ekspozuar në historikun e Git. **Rigjenero çelësin** në Google AI Studio dhe lexoje vetëm nga `GOOGLE_API_KEY` (hiq default-in nga kodi).
- **Fonti:** përdoret DejaVu Sans (ekziston në Linux). Dizajni origjinal ka font gjerë display (si Syne/Unbounded) për titullin; për të ngjashëm instalo një font `.ttf` dhe ndrysho `FONT_REGULAR`/`FONT_BOLD`. Në Windows/Mac rruga `/usr/share/fonts/...` nuk ekziston — duhet përshtatur.
- **Logoja** (`image1.png`) ende nuk vizatohet në carousel.
- Render-i është testuar vetëm me të dhëna mock; thirrja reale te Gemini nuk është provuar nga sandboxi.
- Një PNG i vetëm (një slide). Carousel me shumë slide nuk është implementuar.

## 7. Si ta vazhdosh nga një chat tjetër në Claude Code

1. Hap Claude Code në një folder bosh ose te kopja e repo-s.
2. Nëse nuk e ke repo-n lokalisht, ngjit këtë:

   > Clone `https://github.com/Edisiol/Data_Projects_Gemini.git`, kalo te dega `claude/build-carousel-app-eViF7`, lexo `PROJECT.md` dhe `CLAUDE.md`, pastaj vazhdo me: *(shkruaj çfarë dëshiron)*.

3. Në Claude Code web (claude.ai/code) zgjidh repo-n `Edisiol/Data_Projects_Gemini` dhe degën e mësipërme; skedari `CLAUDE.md` ngarkohet vetvetiu.
4. Kur mbaron, bëj commit dhe push te e njëjta degë (`git push -u origin claude/build-carousel-app-eViF7`).

Shembuj kërkesash për chat-in e ri:
- "Shto logon `image1.png` në header-in e carousel-it."
- "Gjenero carousel me shumë slide (cover + një slide për çdo këshillë + CTA)."
- "Hiq çelësin API nga kodi dhe përdor `st.secrets` / variabël mjedisi."
- "Përshtat fontet që të punojnë edhe në Windows."
