import sys
import os
import io
import time
from playwright.sync_api import sync_playwright
from PIL import Image

def export_deck(html_path="index.html", output_pdf="presentation-deck.pdf", output_vector_pdf="presentation-deck-vector.pdf"):
    abs_html = os.path.abspath(html_path)
    file_url = f"file:///{abs_html.replace(os.sep, '/')}"
    out_pdf_abs = os.path.abspath(output_pdf)
    out_vector_abs = os.path.abspath(output_vector_pdf)

    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expanduser("~") + r"\AppData\Local\Google\Chrome\Application\chrome.exe"
    ]
    executable_path = None
    for p in chrome_paths:
        if os.path.exists(p):
            executable_path = p
            break

    print(f"[EXPORT] Loading presentation from: {file_url}")
    print(f"[EXPORT] Using browser binary: {executable_path or 'Bundled Chromium'}")

    with sync_playwright() as p:
        launch_kwargs = {
            "headless": True,
            "args": [
                "--disable-gpu",
                "--allow-file-access-from-files",
                "--no-sandbox",
                "--disable-web-security"
            ]
        }
        if executable_path:
            launch_kwargs["executable_path"] = executable_path

        browser = p.chromium.launch(**launch_kwargs)
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            device_scale_factor=1.5
        )
        page = context.new_page()
        page.goto(file_url, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(1000)

        # Hide interactive overlays and transitions
        page.add_style_tag(content="""
            #deck-controls, #overview-modal { display: none !important; }
            * { transition: none !important; animation: none !important; }
        """)

        total_slides = page.evaluate("totalSlides")
        print(f"[EXPORT] Total slides detected: {total_slides}")

        slide_images = []
        for idx in range(total_slides):
            print(f"[EXPORT] Capturing slide {idx + 1} of {total_slides}...")
            page.evaluate(f"goToSlide({idx})")
            page.wait_for_timeout(350)
            
            stage = page.locator("#deck-stage")
            img_bytes = stage.screenshot()
            pil_img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
            slide_images.append(pil_img)

        # Pipeline A: Compile high-resolution raster PDF
        if slide_images:
            print(f"[EXPORT] Compiling {len(slide_images)} slides into raster PDF: {out_pdf_abs}")
            slide_images[0].save(
                out_pdf_abs,
                "PDF",
                resolution=100.0,
                save_all=True,
                append_images=slide_images[1:]
            )
            print(f"[EXPORT] Raster PDF created successfully ({os.path.getsize(out_pdf_abs) / (1024 * 1024):.2f} MB)")

        # Pipeline B: Compile vector print PDF
        try:
            print(f"[EXPORT] Generating vector print PDF: {out_vector_abs}")
            page.emulate_media(media="print")
            page.pdf(
                path=out_vector_abs,
                width="1920px",
                height="1080px",
                print_background=True,
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                prefer_css_page_size=True
            )
            print(f"[EXPORT] Vector PDF created successfully ({os.path.getsize(out_vector_abs) / (1024 * 1024):.2f} MB)")
        except Exception as e:
            print(f"[WARN] Vector PDF generation note: {e}")

        browser.close()
        print(f"[EXPORT] All export operations finished successfully.")

if __name__ == "__main__":
    h = sys.argv[1] if len(sys.argv) > 1 else "index.html"
    r = sys.argv[2] if len(sys.argv) > 2 else "presentation-deck.pdf"
    v = sys.argv[3] if len(sys.argv) > 3 else "presentation-deck-vector.pdf"
    export_deck(h, r, v)
