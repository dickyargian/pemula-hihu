import sys
import os
from playwright.sync_api import sync_playwright

def capture_slide(slide_num=1, html_path="index.html", output_dir="."):
    idx = slide_num - 1
    abs_html = os.path.abspath(html_path)
    file_url = f"file:///{abs_html.replace(os.sep, '/')}"
    out_file = os.path.abspath(os.path.join(output_dir, f"slide_{slide_num}_preview.png"))
    
    # Try finding system Chrome, otherwise fallback to Playwright bundled Chromium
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

    with sync_playwright() as p:
        launch_kwargs = {
            "headless": True,
            "args": ["--disable-gpu", "--allow-file-access-from-files", "--no-sandbox"]
        }
        if executable_path:
            launch_kwargs["executable_path"] = executable_path

        browser = p.chromium.launch(**launch_kwargs)
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            device_scale_factor=2 # 2x Retina scale for inspection
        )
        page = context.new_page()
        page.goto(file_url, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(600)

        # Hide overlays
        page.add_style_tag(content="#deck-controls, #overview-modal { display: none !important; }")

        # Navigate to target slide
        page.evaluate(f"goToSlide({idx})")
        page.wait_for_timeout(500)

        stage = page.locator("#deck-stage")
        stage.screenshot(path=out_file)
        browser.close()

    print(f"[CAPTURE SUCCESS] Slide {slide_num} saved to: {out_file}")
    return out_file

if __name__ == "__main__":
    slide_no = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    html = sys.argv[2] if len(sys.argv) > 2 else "index.html"
    capture_slide(slide_no, html)
