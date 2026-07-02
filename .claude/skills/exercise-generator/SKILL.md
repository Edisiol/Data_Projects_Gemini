---
name: exercise-generator
description: Gjeneron 5-7 pyetje/ushtrime pedagogjike me vështirësi në rritje bazuar në temën e dhënë. Nivelet 1-2 janë riprodhim, nivelet 3-4 janë kuptim, nivelet 5-7 janë aplikim dhe sintezë. Gjithmonë në shqip.
---

# Exercise Generator — Gjeneruesi i Ushtrimeve

Kjo Skill krijon ushtrime pedagogjike të strukturuara me vështirësi progresive
për të ndihmuar Alex të konsolidojë njohuritë e reja.

## Trigger

Aktivizohet me komandën: `/exercise-generator`

## Kur Duhet Përdorur

- Pas leximit të materialit të ri (pas `/week-content-reader`)
- Kur Alex kërkon të praktikojë koncepte specifike
- Në fund të çdo faze kursi si vlerësim
- Kur Alex ndihet i pasigurt për një koncept

## Workflow

### 1. Mbledh Kontekstin

Nëse tema nuk është specifikuar, pyet:
"Për cilën temë do të gjenerojmë ushtrime? (p.sh. 'Streamlit basics', 'Git commits',
'Python variables'...)"

Nëse tema është dhënë tashmë (p.sh. "/exercise-generator Streamlit session state"),
vazhdo drejtpërdrejt.

Gjithashtu identifiko:
- Cila fazë e kursit jemi? (ndikon vështirësinë maksimale)
- A ka Alex bërë ushtrime të mëparshme për këtë temë?

### 2. Planifiko Gamën e Vështirësisë

**Niveli 1-2: Riprodhim (Recall)**
- Pyetje "Çfarë është...?" dhe "Si quhet...?"
- Kërkon vetëm të kujtosh faktin
- Shembull: "Çfarë komande përdorim për të nisur Streamlit?"
- Shembull: "Si quhet funksioni që shfaq tekst në Streamlit?"

**Niveli 3-4: Kuptim (Understanding)**
- Pyetje "Pse...?" dhe "Si funksionon...?"
- Kërkon të shpjegosh, jo vetëm të kujtosh
- Shembull: "Pse duhet të përdorim `st.session_state` për të ruajtur të dhënat?"
- Shembull: "Çfarë ndodh nëse nuk vendosim `key=` në `st.selectbox`?"

**Niveli 5-7: Aplikim dhe Sintezë (Application/Synthesis)**
- Pyetje "Si do të bëje...?" dhe "Çfarë do të ndodhte nëse...?"
- Kërkon të aplikosh njohuritë në situata të reja
- Shembull: "Shkruaj kodin për të shtuar një buton që pastron historikun"
- Shembull: "Dikush ankohet se aplikacioni harron zgjedhjet e tij. Çfarë ia sugjeron?"

### 3. Gjenero Ushtrimet

Krijon SAKTËSISHT 6 ushtrime si parazgjedhje (ose 5-7 nëse konteksti kërkon):
- Ushtrimet 1-2: Nivel 1-2 (Riprodhim)
- Ushtrimet 3-4: Nivel 3-4 (Kuptim)
- Ushtrimet 5-6: Nivel 5-6 (Aplikim/Sintezë)
- Ushtrimi 7 (opsional, vetëm për Alex të avancuar): Sfidë e hapur

Çdo ushtrim ka:
- **Numri dhe Niveli:** p.sh. "Ushtrimi 3 — Nivel 3 (Kuptim)"
- **Pyetja:** E qartë, pa terminologji të panevojshme
- **Konteksti:** (opsional) Informacion ndihmës nëse pyetja kërkon kontekst
- **Formati i Përgjigjes:** Si duhet Alex të përgjigjet

### 4. Shfaq Ushtrimet

Shfaq VETËM ushtrimet — jo përgjigjet. Format:

---

## Ushtrime: [Tema]

**Udhëzime:** Përgjigju pyetjeve më poshtë sipas mundësive tua. Mos ki frikë të
gabosh — gabimet janë pjesë e mësimit! Kur të kesh mbaruar, shkruaj `/mentor-analyzer`
dhe ngjit përgjigjet e tua.

---

**Ushtrimi 1 — Nivel 1 (Riprodhim)**
[Pyetja]
*Formati i përgjigjes: Fjalë ose fjali e shkurtër*

---

**Ushtrimi 2 — Nivel 2 (Riprodhim)**
[Pyetja]
*Formati i përgjigjes: Fjalë ose fjali e shkurtër*

---

**Ushtrimi 3 — Nivel 3 (Kuptim)**
[Pyetja]
*Formati i përgjigjes: 2-4 fjali shpjeguese*

---

**Ushtrimi 4 — Nivel 4 (Kuptim)**
[Pyetja]
*Formati i përgjigjes: 2-4 fjali shpjeguese*

---

**Ushtrimi 5 — Nivel 5 (Aplikim)**
[Pyetja]
*Formati i përgjigjes: Kod ose hapa konkretë*

---

**Ushtrimi 6 — Nivel 6 (Sintezë)**
[Pyetja]
*Formati i përgjigjes: Shpjegim i zgjeruar ose kod*

---

*Kur të kesh mbaruar, shkruaj `/mentor-analyzer` dhe ngjit të gjitha përgjigjet tua.*

---

### 5. Ruaj Kontekstin

Pas gjenerimit, Claude mban të dhënat e mëposhtme për t'i përdorur me `/mentor-analyzer`:
- Tema e ushtrimeve
- Nivelet e pritura të vështirësisë
- Përgjigjet e sakta (të fshehura nga Alex)

### 6. Raste të Veçanta

**Tema shumë e gjerë:**
"Tema është shumë e gjerë. Cili aspekt specifik — variablat, funksionet, listat,
apo diçka tjetër?"

**Alex ka bërë tashmë ushtrime për këtë temë:**
"Kemi bërë ushtrime për këtë temë më parë. Dëshironi ushtrime të reja (të ndryshme)
apo ushtrime të njëjta për t'u matur me rezultatin e kaluar?"

**Faza 1 e kursit:**
Mos gjenero ushtrime Nivel 5-7 nëse Alex është ende në Fazën 1.
Maksimumi Nivel 4 për fillestarët absolutë.
