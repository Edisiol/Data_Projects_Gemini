# README — CLAUDE COURSE

Mirë se erdhe në CLAUDE COURSE! Ky është kursi yt personal për të mësuar Claude Code
me gjuhën shqipe.

---

## Si ta Nxjerrësh ZIP-in

1. Gjej skedarin `course-project.zip` (ku e ke shkarkuar)
2. Kliko me të djathtën mbi të
3. Zgjidh **"Extract All..."** (Windows) ose **"Shpaketoj Këtu"**
4. Shko te dosja e nxjerrë

---

## Ku ta Vendosësh

Vendose dosjen e nxjerrë në këtë rrugë:

```
C:\Users\User\CLAUDE-COURSE\
```

Pasi ta vendosësh, struktura duhet të duket kështu:

```
C:\Users\User\CLAUDE-COURSE\
├── CLAUDE.md
├── README.md
├── app.py
├── requirements.txt
├── docs\
└── .claude\
```

---

## Si të Hapësh VS Code

1. Hap **VS Code**
2. Shko te **File > Open Folder...**
3. Navigo te `C:\Users\User\CLAUDE-COURSE\`
4. Kliko **"Select Folder"**

Tani VS Code ka hapur projektin tënd.

---

## Si të Aktivizosh Claude Code

### Opsioni 1: Nëpërmjet terminalit (CLI)
1. Hap terminalin në VS Code: **Terminal > New Terminal**
2. Shkruaj:
   ```
   claude
   ```
3. Prit derisa Claude Code të niset

### Opsioni 2: Nëpërmjet extension-it
1. Kliko ikonën Claude Code në shiritin e majtë të VS Code
2. Nëse nuk e sheh, instalo extension-in: **"Claude Code"** nga Anthropic

---

## Prompti i Parë — Kopjoje Saktësisht

Kur Claude Code të hapet, kopjo dhe ngjit SAKTËSISHT këtë tekst:

```
Pershendetje! Jam Alex dhe ky eshte sesioni im i pare me Claude Code.
Lexo skedarin CLAUDE.md dhe nis kursin sipas udhezimeve aty.
Fillojme me Fazen 1: Orientimi. Flisni vetem shqip.
```

Shtypni **Enter** dhe prisni.

---

## Çfarë Duhet të Ndodhë

Pas promptit të parë, Claude Code duhet të:
1. Konfirmojë se lexoi CLAUDE.md
2. Tregojë mesazhin e mirëseardhjes në shqip
3. Pyetë nëse jeni gati të filloni Fazën 1

Nëse nuk ndodh kjo, shikoni seksionin e mëposhtëm.

---

## Zgjidhja e Problemeve (Troubleshooting)

### Problem: Claude Code flet anglisht
**Zgjidhja:** Shkruaj: `Vazhdoni vetëm shqip. Lexoni sërish CLAUDE.md`

### Problem: Claude Code nuk gjen CLAUDE.md
**Zgjidhja:** Kontrollo që jeni në dosjen e duhur:
- Terminali duhet të tregojë: `C:\Users\User\CLAUDE-COURSE>`
- Nëse jo, shkruaj: `cd C:\Users\User\CLAUDE-COURSE`

### Problem: "claude" nuk njihet si komandë
**Zgjidhja:** Claude Code nuk është instaluar. Shko te dokumentacioni zyrtar i
Anthropic dhe ndiq udhëzimet e instalimit për Windows.

### Problem: app.py nuk punon
**Zgjidhja:** Instalo paketat e nevojshme duke shkruar në terminal:
```
pip install -r requirements.txt
```

### Problem: Çelësi Gemini API nuk funksionon
**Zgjidhja:** Çelësi në app.py mund të jetë skaduar. Merr çelës të ri nga
Google AI Studio dhe zëvendësoje rreshtin 6 të app.py.

---

## Skills të Disponueshme

Gjatë kursit mund të përdorësh këto komanda direkt me Claude Code:

| Komanda | Çfarë bën |
|---------|-----------|
| `/mentor-analyzer` | Analizon përgjigjen tënde dhe jep feedback |
| `/week-content-reader` | Lexon materialin e javës aktuale |
| `/exercise-generator` | Gjeneron ushtrime për temën aktuale |

---

## Kontakti

Nëse ke probleme të pazgjidhura, kontakto tutorin tënd.

Suksese, Alex! Udhëtimi po fillon.
