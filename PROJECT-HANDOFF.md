# PROJECT-HANDOFF — CLAUDE COURSE

Ky skedar të ndihmon ta gjesh dhe ta vazhdosh projektin nga një chat tjetër në Claude Code,
pa pasur nevojë për historikun e chat-it origjinal.

---

## 1. Çfarë është ky projekt

Një paketë kursi në shqip ("CLAUDE COURSE") për të mësuar Claude Code, ndërtuar sipër një
aplikacioni ekzistues Streamlit + Google Gemini ("Data Project Generator").

Përbëhet nga:
- `CLAUDE.md` — "truri" i kursit (rregulla, 5 faza, stili i komunikimit). Claude Code e lexon vetë.
- `README.md` — udhëzime për përdoruesin (si ta hapë, prompti i parë, troubleshooting).
- `docs/GJUHA-E-KURSIT.md` — rregulli "shqip gjithmonë".
- 3 Skills në `.claude/skills/`: `mentor-analyzer`, `week-content-reader`, `exercise-generator`.
- `course-project.zip` — arkivi me 6 skedarët e kursit (pa `app.py` dhe `requirements.txt`).
- `app.py` + `requirements.txt` — aplikacioni origjinal Streamlit/Gemini.

---

## 2. Ku ndodhet (repo)

| Çfarë | Vlera |
|-------|-------|
| Repo | https://github.com/Edisiol/Data_Projects_Gemini |
| Branch i punës | `claude/create-course-project-zip-HnPB3` |
| Commit i kursit | `6e4a9a2` — "Add CLAUDE COURSE project structure with ZIP" |
| Branch kryesor | `main` (commit `45eb2f6`) — **nuk** i ka ende skedarët e kursit |
| Branch tjetër | `claude/build-carousel-app-eViF7` — i palidhur me këtë kurs |

Linku i branch-it:
https://github.com/Edisiol/Data_Projects_Gemini/tree/claude/create-course-project-zip-HnPB3

Shkarkim i drejtpërdrejtë i ZIP-it (nëse repo është private, duhet të jesh i loguar në GitHub):
https://github.com/Edisiol/Data_Projects_Gemini/raw/claude/create-course-project-zip-HnPB3/course-project.zip

Skedarët e kursit janë vetëm në branch-in e punës. Për t'i pasur në `main` duhet hapur dhe
bashkuar një Pull Request (nuk është krijuar ende).

---

## 3. Si ta hapësh nga një chat tjetër në Claude Code

### Opsioni A — Claude Code në web/cloud (claude.ai/code)
1. Hap një sesion të ri dhe zgjidh repo-n `Edisiol/Data_Projects_Gemini`.
2. Zgjidh branch-in `claude/create-course-project-zip-HnPB3`.
3. Ngjit promptin e pjesës 4.

### Opsioni B — Claude Code në kompjuterin tënd (CLI / VS Code)
```bash
git clone https://github.com/Edisiol/Data_Projects_Gemini.git
cd Data_Projects_Gemini
git checkout claude/create-course-project-zip-HnPB3
claude
```

### Opsioni C — Vetëm ZIP-i (për kursantin)
Shkarko `course-project.zip`, ekstrakto te `C:\Users\User\CLAUDE-COURSE\`, hap folderin në VS Code,
shkruaj `claude` në terminal dhe ndiq `README.md`.

---

## 4. Prompti për të vazhduar nga chat-i i ri

```
Ky projekt është "CLAUDE COURSE" (repo Edisiol/Data_Projects_Gemini, branch
claude/create-course-project-zip-HnPB3). Lexo PROJECT-HANDOFF.md dhe CLAUDE.md,
pastaj më trego shkurt çfarë ekziston dhe çfarë mbetet pa u bërë.
Fol shqip gjithmonë.
```

---

## 5. Statusi aktual

Bërë dhe e publikuar në branch:
- [x] `CLAUDE.md` (9 seksione)
- [x] `README.md`
- [x] `docs/GJUHA-E-KURSIT.md`
- [x] 3 SKILL.md
- [x] `course-project.zip` (verifikuar: 6 skedarë + direktoritë)

Nuk është bërë / hapa të mundshëm:
- [ ] Pull Request drejt `main` (nuk është krijuar, sepse nuk u kërkua)
- [ ] Dosjet e materialit `javë-1/` ... `javë-5/` (`CLAUDE.md` i referon, por nuk ekzistojnë ende;
      `/week-content-reader` do të raportojë "dosja nuk ekziston" derisa të shtohen)
- [ ] Testim real i kursit në Claude Code (kontrollo që Claude flet shqip dhe ndalon pas çdo faze)

---

## 6. Kujdes: çelës API i ekspozuar

`app.py` rreshti 6 ka një çelës Google API të shkruar direkt në kod dhe të publikuar në GitHub.
Duhet **revokuar/rinovuar** në Google AI Studio dhe zëvendësuar me variabël mjedisi
(p.sh. `os.environ["GOOGLE_API_KEY"]` ose `st.secrets`). `CLAUDE.md` e trajton këtë si temë
mësimore në Fazën 3, por rreziku është real që tani.

---

## 7. Shënime teknike

- Aplikacioni nisë me `streamlit run app.py` (port 8501). Modeli në kod: `gemini-pro`
  (mund të jetë i vjetruar; kontrollo modelet aktuale të Gemini).
- `requirements.txt`: `streamlit==1.31.1` dhe `google-generativeai`.
- `.devcontainer/devcontainer.json`: Python 3.11.
- Skills ndjekin zinxhirin: `week-content-reader` → `exercise-generator` → `mentor-analyzer`.
- Nëse ndryshon ndonjë skedar të kursit, rigjenero ZIP-in:
  ```bash
  zip -r course-project.zip CLAUDE.md README.md docs/ .claude/
  ```
