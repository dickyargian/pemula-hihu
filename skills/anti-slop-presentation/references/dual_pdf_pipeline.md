# Dual-Pipeline PDF Export Architecture (Playwright)

## Overview

Presentations built in HTML/CSS provide unparalleled flexibility, responsive styling, and web font rendering, but presenting or submitting them often requires an immutable PDF document. 

Default browser "Print to PDF" dialogs almost always fail:
- They break aspect ratios (clipping 16:9 slides onto A4/Letter paper).
- They create blank pages due to subpixel overflow.
- They drop web fonts if rendering starts before `@font-face` loads.
- They render interactive controls (buttons, modals) into the exported slides.

To eliminate these issues, this architecture implements an **automated headless Chromium Playwright pipeline** generating two distinct deliverables:
1. **Raster PDF (100 DPI / 1.5x Scale):** Pixel-perfect image compilation where every slide is guaranteed identical to the screen render.
2. **Vector Print PDF:** High-fidelity print document preserving text selection and searchability.

---

## Technical Pipeline Architecture

```
[index.html] 
     |
     v
[Playwright Headless Chromium]
  ├── Viewport: 1920 x 1080
  ├── Device Scale Factor: 1.5x (or 2.0x for Retina)
  ├── Wait for document.fonts.ready
  ├── Inject CSS Override: #deck-controls, #overview-modal { display: none !important; }
  │
  ├── PIPELINE A (Raster PDF):
  │    ├── Loop goToSlide(0 .. N-1)
  │    ├── Capture #deck-stage.screenshot() -> PIL Image (RGB)
  │    └── PIL Image.save("deck.pdf", save_all=True, append_images=...)
  │
  └── PIPELINE B (Vector PDF):
       ├── page.emulate_media(media="print")
       └── page.pdf(width="1920px", height="1080px", print_background=True, prefer_css_page_size=True)
```

---

## Step-by-Step Implementation Details

### 1. Font Synchronization
Never capture a slide before web fonts are fully settled in browser cache:
```python
page.goto(file_url, wait_until="networkidle")
page.evaluate("document.fonts.ready")
page.wait_for_timeout(1000)
```

### 2. Stripping Interactive Overlays
Before cycling slides, inject a runtime stylesheet disabling UI controls and transitions:
```python
page.add_style_tag(content="""
    #deck-controls, #overview-modal { display: none !important; }
    * { transition: none !important; animation: none !important; }
""")
```

### 3. Loop Navigation
Iterate through all slides via the deck's JavaScript state machine:
```python
total_slides = page.evaluate("totalSlides")
slide_images = []

for idx in range(total_slides):
    page.evaluate(f"goToSlide({idx})")
    page.wait_for_timeout(350) # Allow DOM paints to settle
    
    stage = page.locator("#deck-stage")
    img_bytes = stage.screenshot()
    pil_img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
    slide_images.append(pil_img)
```

### 4. Compilation to High-Resolution PDF
Using Pillow (`PIL`), assemble the slide array into a unified PDF:
```python
slide_images[0].save(
    "presentation-deck.pdf",
    "PDF",
    resolution=100.0,
    save_all=True,
    append_images=slide_images[1:]
)
```

### 5. Benefits of the Dual Approach
- **Raster PDF:** Immune to OS font substitution, identical on Windows, Mac, Linux, and iOS. Zero chance of text reflow.
- **Vector PDF:** Preserves hyper-crisp vector typography for printing on large format plotters or high-DPI displays.
