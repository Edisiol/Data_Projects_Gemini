---
name: week-content-reader
description: Lexon materialin e kursit nga dosjet javore (javë-1/, javë-2/, etj.) dhe nxjerr konceptet kyçe, fjalorin teknik dhe objektivat e të nxënit. Përdore në fillim të çdo jave të re ose kur Alex duhet të rifreskoj materialin.
---

# Week Content Reader — Lexuesi i Materialit Javor

Kjo Skill lexon skedarët e materialit të kursit nga dosjet `javë-N/` dhe krijon
një përmbledhje pedagogjike të strukturuar për të ndihmuar mësimin.

## Trigger

Aktivizohet me komandën: `/week-content-reader`

## Kur Duhet Përdorur

- Në fillim të çdo jave të re kursi
- Kur Alex duhet të rifreskoj konceptet para një ushtrimi
- Kur duhet të identifikohen lidhjet ndërmjet javëve
- Para gjenerimit të ushtrimeve me `/exercise-generator`

## Workflow

### 1. Identifiko Javën

Pyet Alex: "Cilin javë dëshironi ta lexoni? (p.sh. java-1, java-2...)"

Ose nëse Alex ka specifikuar tashmë (p.sh. "/week-content-reader java 3"), vazhdo
direkt me javën e dhënë.

### 2. Gjej Dosjen dhe Skedarët

Kërko dosjen `javë-N/` ku N është numri i javës. Shiko formatet e mundshme:
- `javë-1/` (me theks)
- `jave-1/` (pa theks)
- `week-1/` (anglisht, nëse ekziston)

Brenda dosjes, lexo të gjithë skedarët e disponueshëm:
- Skedarë `.md` (Markdown) — lexohen drejtpërdrejt
- Skedarë `.pdf` — nxjerr tekstin kryesor
- Skedarë `.txt` — lexohen drejtpërdrejt
- Skedarë `.py` — kodi i shembujve

### 3. Nxjerr Konceptet Kyçe

Nga materiali i lexuar, identifiko:

**Konceptet Kryesore (maksimum 5):**
Konceptet më të rëndësishme që Alex duhet të kuptojë nga kjo javë.
Shpjego secilën me 1-2 fjali të thjeshta.

**Fjalore Teknik (10-15 terma):**
Termat teknikë të rinj të kësaj jave me shpjegimin shqip.
Format: `term_anglisht` — shpjegim shqip

**Objektivat e të Nxënit:**
Çfarë duhet të jetë i aftë të bëjë Alex pas kësaj jave.
Formulohu si: "Pas kësaj jave, Alex do të jetë i aftë të..."

**Lidhjet me Javën e Mëparshme:**
Si ndërtohet kjo javë mbi javën e kaluar?
(Kalo nëse është java e parë)

### 4. Krijoni Planin e Leximit

Sugjero rendin optimal të leximit të materialit:
1. Fillo me [skedar fillestar] — arsyeja
2. Pastaj lexo [skedar i dytë] — arsyeja
3. Mbaro me [skedar praktik] — arsyeja

### 5. Shfaq Rezultatin

Shfaq gjithçka në këtë format:

---

## Materiali i Javës [N]: [Titull i Javës]

### Konceptet Kryesore
[Lista me shpjegime]

### Fjalore Teknik
[Lista terme — shpjegime]

### Pas Kësaj Jave Do të Jesh i Aftë të:
[Lista objektivash]

### Lidhja me Javën e Kaluar
[Shpjegim ose "Kjo është java e parë"]

### Rendi i Rekomanduar i Leximit
[Lista e numëruar]

---

### 6. Ofro Hapin Tjetër

Pas shfaqjes, pyet:
"A dëshiron të gjenerojmë ushtrime për këtë material? Shkruaj `/exercise-generator`
ose thuaj 'po' dhe do të fillojmë."

### Raste të Veçanta

**Dosja nuk ekziston:**
"Dosja `javë-N/` nuk ekziston ende. Materiali i kësaj jave nuk është shtuar ende.
Dëshironi të shikoni materialin e javëve të disponueshme?"

**Dosja është bosh:**
"Dosja `javë-N/` ekziston por nuk ka skedarë. Kontaktoni tutorin për të marrë
materialin."

**Format i panjohur:**
Nëse skedari nuk mund të lexohet, raporto: "Skedari `[emri]` ka format që nuk
mund ta lexoj. Skedarët e mbështetur janë: .md, .pdf, .txt, .py"
