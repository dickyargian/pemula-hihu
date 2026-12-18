# Anti-Slop Executive Presentation: Detailed Design & Layout Rules

## 1. Dimensional Standard & Aspect Ratio

- **Standard Size:** 1920px width by 1080px height (Strict 16:9).
- **CSS Stage Container:**
  ```css
  #deck-stage {
    width: 1920px;
    height: 1080px;
    position: relative;
    box-shadow: 0 30px 90px rgba(14, 28, 79, 0.12), 0 10px 30px rgba(0, 0, 0, 0.08);
    overflow: hidden;
    display: flex;
    flex-direction: column;
    background-color: var(--bg-canvas);
  }
  ```
- **Scale Factor on Different Displays:**
  For screens smaller than 1920x1080, use CSS scale transforms or viewport meta:
  ```css
  body {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    background-color: var(--bg-stage);
  }
  ```

---

## 2. Color Tokens & Contrast Ratios

### The Old Money Alabaster Palette
| Token | Hex / Value | Semantic Use |
| :--- | :--- | :--- |
| `--bg-stage` | `#e3ded5` | Outer browser viewport background |
| `--bg-canvas` | `#f3efe8` | Warm parchment slide canvas |
| `--card-bg` | `#ffffff` | Elevated primary card surfaces |
| `--card-tint` | `rgba(243, 239, 232, 0.65)` | Subordinate card surfaces |
| `--text-white` | `#0e1c4f` | Primary headlines, bold emphasis, deep navy ink |
| `--text-silver` | `#334155` | Secondary body text, subheadings, explanations |
| `--text-muted` | `#64748b` | Tertiary kickers, metadata, breadcrumbs |
| `--accent-cyan` | `#0070ba` | Brand blue, primary callout points |
| `--accent-amber` | `#c5832b` | Gold/brass accent, highlights, quotes |
| `--accent-emerald`| `#0d8253` | Positive KPIs, uptime stats, metrics |
| `--border-hairline`| `rgba(14, 28, 79, 0.08)` | Crisp dividers and card borders |
| `--border-subtle` | `rgba(14, 28, 79, 0.15)` | Active borders and emphasis dividers |

### Strict Negative Palette Rules
- ❌ **No pure black text on pure white:** Do not use `#000000` text on `#ffffff`. Use `#0e1c4f` (Deep Navy) or `#1e293b`.
- ❌ **No harsh saturated gradients:** Never use generic purple-to-pink or cyan-to-purple CSS gradients.
- ❌ **No unstyled dark mode:** Never default to `#000000` or `#0f172a` without sophisticated typographic tuning.

---

## 3. Typographic System & Hierarchy

### Three Font Disciplines
1. **Headings:** `'Space Grotesk', sans-serif`
   - Weight: `700` for Slide Headlines (`font-size: 2.2rem - 3.1rem; line-height: 1.15; letter-spacing: -0.035em`)
   - Weight: `600` for Card Headings (`font-size: 1.1rem - 1.35rem; line-height: 1.25`)
2. **Body Prose:** `'Plus Jakarta Sans', sans-serif`
   - Weight: `400` / `500` for Subnarratives (`font-size: 0.98rem - 1.05rem; line-height: 1.6`)
   - Weight: `600` for Item Titles & Key Points
3. **Numbers & Metadata:** `'JetBrains Mono', monospace`
   - Weight: `700` for Hero KPI Numbers (`font-size: 3.2rem - 3.8rem; letter-spacing: -0.04em`)
   - Weight: `500` for Slide Counters, NRP, timestamps (`font-size: 0.72rem - 0.8rem`)

---

## 4. Layout Archetypes (Anti-Boring Variety)

Rotate across these layout archetypes across a deck. Never repeat the exact same layout three times consecutively:

1. **Split 55/45 (Hero Storyline):**
   Left: Narrative headline, italic executive pull-quote, presenter badge.
   Right: Large contextual photograph in `.media-frame` (e.g. Slide 1).
2. **Four-Column Executive Brief (Summary Flow):**
   Four equal vertical cards with subtle hairline dividers, tracking:
   `01 Latar Belakang` -> `02 Tantangan` -> `03 Solusi` -> `04 Hasil Bisnis` (e.g. Slide 2).
3. **Hero KPI + Bento Grid (Scale & Volume):**
   Left: Massive hero metric number with contextual descriptor.
   Right: 2x2 grid of supporting facts with icons and micro-bars (e.g. Slide 4).
4. **Three-Card Visual Triptych (Process / Pillars):**
   Three tall cards, each featuring:
   - Dedicated photo (180px height).
   - Pillar badge & title.
   - Bullet-less bold takeaway paragraph (e.g. Slide 10).
5. **Interactive Matrix / Flow Diagram:**
   Multi-column architectural flow mapping inputs, processes, and outputs with directional connectors (e.g. Slide 9).
6. **Executive Closing Card (Wrap-up):**
   Left: Authoritative thesis statement + 3 summary pill tags.
   Right: Structured presenter dossier with verified institutional / partner logos (e.g. Slide 15).

---

## 5. Micro-Copy & Punctuation Rules

1. **Zero-Colon Rule:** Never write `Field: Value`. Write `Field — Value` or wrap in a structured flex container.
2. **Zero-Bracket Rule:** Remove any prompt leftover brackets `[...]`, `[1]`, or `[cite]`.
3. **Em-Dash Pacing:** Use the em-dash (`—`) with spaces for pause and explanation: `Skala Transaksi Masif — Memproses 12,4 miliar transaksi...`
4. **Headline Brevity:** Maximum 2 lines for main slide headline. Maximum 3 lines for subnarrative.
5. **Quotation Treatment:** Quotes must feature a 3px vertical accent border on the left (`border-left: 3px solid var(--accent-amber); padding-left: 1.25rem; font-style: italic;`).
