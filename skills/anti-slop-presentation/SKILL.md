---
name: anti-slop-presentation
description: "Elite Anti-Slop Executive Presentation Architecture. Framework for crafting high-end editorial 16:9 presentation slide decks (HTML/CSS + dual PDF raster & vector export). Eliminates generic AI presentation slop, enforces editorial typography, zero colons, balanced 16:9 vertical centration, 1-to-1 visual-semantic mapping, institutional emblem integration, and automated Playwright PDF compilation."
metadata:
  version: "1.0.0"
  status: "active"
  category: "design"
  tags: ["presentation", "slides", "deck", "anti-slop", "editorial", "html-presentation", "pdf-export", "playwright"]
---

# Anti-Slop Executive Presentation Architecture

A battle-tested, end-to-end framework for building world-class executive, academic, and strategic presentation decks that refuse to look like generic AI output.

Standard AI presentation tools and default prompt completions generate **"presentation slop"**: predictable 3-bullet cards, uncalibrated dark neon grids, low-contrast text, repeated stock images, excessive colons (`:`), and awkward vertical spacing. This skill codifies the exact structural, typographic, visual, and programmatic rules required to deliver high-taste, publication-grade slide decks.

---

## 1. The Core Philosophy: Defeating Presentation Slop

Generic AI presentations fail because they treat slides as containers for fragmented bullet points rather than **deliberate editorial compositions**. To produce an anti-slop presentation, you must enforce five fundamental pillars:

```
+-----------------------------------------------------------------------------+
|                          THE 5 ANTI-SLOP PILLARS                            |
+-----------------------------------------------------------------------------+
| 1. Old Money / Editorial Tactility  --> Warm alabaster palette, not neon    |
| 2. Punctuation & Copy Discipline    --> Zero colons, em-dashes, no cliches |
| 3. 16:9 Spatial Centration          --> True vertical balance, no top-crowd|
| 4. Visual-Semantic 1-to-1 Mapping   --> Unique grounded photos per point   |
| 5. Dual-Pipeline Web + PDF Engine   --> Automated Playwright compilation   |
+-----------------------------------------------------------------------------+
```

### The Anti-Slop Matrix: Defaults vs. Standard

| Dimension | AI Presentation Slop (Banned) | Anti-Slop Executive Architecture (Mandatory) |
| :--- | :--- | :--- |
| **Canvas Palette** | Harsh `#ffffff` or dark `#0b0f19` with neon cyan/magenta gradients. | **Warm Editorial Alabaster** (`#f3efe8`) with subtle radial depth (`#faecc3` / `#dcd4c6`). |
| **Typography** | Default unstyled Inter, Arial, or Calibri. Monotonous weight. | **Triad Hierarchy**: `Space Grotesk` (display), `Plus Jakarta Sans` (prose), `JetBrains Mono` (data). |
| **Punctuation** | Colons (`:`) after every tag, label, metric, and title. | **Strict Zero-Colon Standard**. Use em-dashes (`—`), font contrast, or pill badges. |
| **Card Layouts** | Monotonous 3-column symmetrical cards with generic vector icons. | **Asymmetric Editorial Flow**: Bento grids, split 55/45, hero stats, and distinct focal cards. |
| **Vertical Space** | Content crammed at the top; massive dead space at the bottom. | **Centrated 16:9 Stage**: `align-items: center; justify-content: center;` with generous breathing room. |
| **Visual Assets** | Glowing glass neural nets, fake 3D bubbles, repeated stock photos. | **Contextual Grounded Imagery**: High-res, authentic, deduplicated photos mapped 1-to-1 to points. |
| **Institutional Crest**| Placed carelessly with wrong background color (e.g. white text on light canvas). | **Chromatically Adapted Emblem**: Official hex matching (`#0161c0`), crisp transparency, top-right rail. |
| **Closing Slide** | "SELESAI", "THANK YOU", "ANY QUESTIONS?", or generic clipart. | **Executive Synthesis**: Strategic takeaways, presenter credential badge, and balanced rujukan logos. |
| **Delivery Engine** | Raw PPT with shifted fonts or static unstyled web pages. | **HTML/CSS Master Stage (1920x1080)** + automated Playwright dual-PDF pipeline (Raster + Vector). |

---

## 2. Color System & Surface Palette

Never use default RGB primaries or generic CSS framework palettes. The presentation canvas must evoke high-end editorial stationery:

```css
:root {
  /* Surface & Canvas (Old Money Warm Alabaster) */
  --bg-stage: #e3ded5;              /* Outer viewport backdrop */
  --bg-canvas: #f3efe8;             /* 16:9 Slide Canvas primary surface */
  --card-bg: #ffffff;               /* Elevated crisp white cards */
  --card-tint: rgba(243, 239, 232, 0.65); /* Subtly tinted secondary cards */
  
  /* Text & Ink Tokens */
  --text-white: #0e1c4f;            /* Primary Headline & Deep Navy Ink */
  --text-silver: #334155;           /* Secondary Editorial Prose / Slate */
  --text-muted: #64748b;            /* Metadata, Kickers & Watermarks */
  
  /* Accent Tokens */
  --accent-cyan: #0070ba;           /* Primary Institutional / Brand Blue */
  --accent-blue: #0e1c4f;           /* Deep Classic Navy */
  --accent-amber: #c5832b;          /* Warm Heritage Gold / Attention Accent */
  --accent-emerald: #0d8253;        /* Positive Metric & Security Emerald */
  --accent-crimson: #a82323;        /* Critical Risk & Alert Crimson */
  
  /* Hairline Borders & Shadows */
  --border-hairline: rgba(14, 28, 79, 0.08); /* Ultra-clean dividers */
  --border-subtle: rgba(14, 28, 79, 0.15);   /* Active boundaries */
  --card-shadow: 0 10px 28px rgba(14, 28, 79, 0.04);
}
```

### Canvas Background Treatment
To avoid a flat, lifeless screen, apply a delicate dual-radial vignette across `.slide-canvas`:
```css
background-color: var(--bg-canvas);
background-image: 
  radial-gradient(circle at 10% 12%, rgba(250, 236, 195, 0.4) 0%, transparent 45%),
  radial-gradient(circle at 90% 88%, rgba(220, 212, 198, 0.3) 0%, transparent 45%);
background-size: 100% 100%;
```

---

## 3. Typographic Hierarchy & Font Triad

Every slide deck built under this skill uses an intentional typographic triad:

1. **Display Headings (`Space Grotesk`, `sans-serif`)**:
   - Weights: 600, 700.
   - Character: Geometric yet warm, tight letter-spacing (`-0.03em` to `-0.04em`), disciplined line-height (`1.1` to `1.2`).
2. **Body & Prose (`Plus Jakarta Sans`, `sans-serif`)**:
   - Weights: 400, 500, 600, 700.
   - Character: International typographic clarity, excellent legibility at micro sizes, line-height `1.55` to `1.65`.
3. **Data, Metrics & Identifiers (`JetBrains Mono`, `monospace`)**:
   - Weights: 500, 600, 700.
   - Character: Technical authority for NRP, ISO codes, percentages (`99,999%`), timestamps, and financial figures.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&family=Plus+Jakarta+Sans:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400;1,600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
```

---

## 4. Strict Punctuation & Copywriting Discipline

### A. The Strict Zero-Colon Mandate
**NEVER use colons (`:`) in visible headings, kickers, card labels, or metadata.**
- ❌ **Slop:** `Pilar 1: Strategi Manajemen`
- ✅ **Anti-Slop:** `Pilar 1 · Strategi Manajemen` or `Pilar 1` as kicker with `Strategi Manajemen` as heading.
- ❌ **Slop:** `Fokus Inti: Ketersediaan non-stop adalah fondasi likuiditas.`
- ✅ **Anti-Slop:** `Fokus Inti — Ketersediaan non-stop adalah fondasi likuiditas.`
- ❌ **Slop:** `NRP: 6032261155`
- ✅ **Anti-Slop:** `NRP 6032261155`
- ❌ **Slop:** `Mata Kuliah: Sistem Informasi`
- ✅ **Anti-Slop:** Use a two-column key-value flex row with `justify-content: space-between;` without any colon.

### B. Elimination of Jargon Redundancy
Do not repeat textbook author names or framework titles in every slide headline.
- ❌ **Slop:** `Diagram Model Sistem Informasi Kenneth C. Laudon Untuk Studi Kasus`
- ✅ **Anti-Slop:** `Diagram Topik Utama Case Study` (Let the kicker or metadata rail carry the course reference).

### C. Elimination of Juvenile Slide Closings
Closing slides must remain executive and understated.
- ❌ **Slop:** Badges that say `SELESAI`, `THE END`, `TAMAT`, `TERIMA KASIH (SELESAI)`.
- ✅ **Anti-Slop:** Clean headline `Terima Kasih`, an authoritative closing thesis quotation, three pillar summary badges, presenter identification card, and centered partner/reference logos.

---

## 5. Layout & Spatial Architecture (16:9 Stage)

### The Golden Geometry
All decks are constructed on an immutable **1920 x 1080 (16:9)** canvas.
```css
#deck-stage {
  width: 1920px;
  height: 1080px;
  position: relative;
  box-shadow: 0 30px 90px rgba(14, 28, 79, 0.12);
  overflow: hidden;
  background-color: var(--bg-canvas);
}
```

### The Three Spatial Rules:
1. **Perimeter Margin:** Every slide has a standard padding of `3rem 4.5rem` (48px top/bottom, 72px left/right).
2. **Vertical Centration (`The Anti-Top-Crowd Rule`):**
   ```css
   .slide-content {
     flex: 1;
     display: flex;
     gap: 2.5rem;
     align-items: center; /* Never let content clump at the top */
     justify-content: center;
     height: 100%;
   }
   ```
3. **The Persistent Two Rails:**
   - **Top Header Rail (Slides 2–15):**
     - Left: Kicker tag (e.g. `Bagian 1 · Ringkasan Studi Kasus`).
     - Right: Course / Academic attribution (e.g. `Sistem dan Teknologi Informasi (A) · Kenneth C. Laudon`).
   - **Bottom Watermark Rail (Slides 1–15):**
     - Left: Presentation Title (e.g. `PayPal Ups Its Digital Resiliency`).
     - Right: Monospace slide counter (e.g. `SLIDE 01 / 15`).

---

## 6. Visual Media & Imagery Guidelines

1. **Visual-Semantic 1-to-1 Mapping**:
   If a slide presents 3 pillars, provide exactly 3 images, each faithfully representing that exact concept (e.g., Standby Team, Training Certification, UPS Power Maintenance). Never add a second row of dummy images just to consume empty space.
2. **Strict Deduplication**:
   Never reuse an image file across different slides. Every visual asset must appear at most once in the entire deck.
3. **Institutional Emblem Adaptation**:
   Always inspect uploaded logos on both light and dark backgrounds. If a logo contains white text intended for dark headers, convert the lettering to official brand colors (e.g., `#0161c0`) before placing it on the light canvas. Place institutional crests on Slide 1 top-right at `height: 44px`.

---

## 7. Reusable Verification & Audit Tools

This skill includes automated Python scripts to verify formatting invariants before delivery:

### 1. Colon Audit (`scripts/detailed_colon_audit.py`)
Scans every slide's HTML tags for stray colons:
```bash
python scripts/detailed_colon_audit.py
```
Expected output: `0 items with colons` across all slides.

### 2. High-Precision Slide Capture (`scripts/capture_slide.py`)
Renders a specific slide via Playwright at 2x scale and saves an inspection PNG:
```bash
python scripts/capture_slide.py 1
```

### 3. Dual-Pipeline PDF Export (`scripts/export_deck_to_pdf.py`)
Generates both:
- **Raster PDF (100 DPI / 1.5x scale)**: Pixel-perfect, zero font shifts, embedded high-res imagery.
- **Vector PDF**: Crisp selectable text with `@media print` CSS rules.
```bash
python scripts/export_deck_to_pdf.py
```

---

## 8. Step-by-Step Execution Protocol for New Decks

When tasked with creating or redesigning a presentation deck:

1. **Step 1: Intent & Storyline Scoping**
   - Identify audience (Executive, C-Level, Academic Jury, Technical Review).
   - Establish narrative arc: Hook -> Challenge -> Strategy (3 Pillars) -> Execution Details -> Measurable Results -> Executive Synthesis.
2. **Step 2: Scaffolding the 16:9 Stage**
   - Deploy `templates/stage_template.html`.
   - Setup color tokens, font imports, slide switcher JavaScript, and modal overview matrix.
3. **Step 3: Asset Curation & Visual Preparation**
   - Gather or generate distinct, high-res photography (minimum 1200x800).
   - Ensure deduplication: 1 photo per unique topic.
   - Prepare transparent institutional logo with contrast-checked colors.
4. **Step 4: Slide-by-Slide Authoring**
   - Enforce 0 colons in all visible text.
   - Apply vertical centering (`align-items: center; justify-content: center;`).
   - Keep kickers uppercase, subnarratives concise, and numbers in `JetBrains Mono`.
5. **Step 5: Automated Verification**
   - Run `detailed_colon_audit.py`. Fix any stray colons immediately.
   - Run `capture_slide.py` for key slides and visually verify alignment and contrast.
6. **Step 6: PDF Compilation & Delivery**
   - Run `export_deck_to_pdf.py` to produce both high-resolution raster and vector PDFs.
   - Present final visual proofs and downloadable deliverables to the user.
