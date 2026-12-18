import sys
import os
import re
from bs4 import BeautifulSoup

def audit_colons(html_path="index.html"):
    if not os.path.exists(html_path):
        print(f"[ERROR] HTML file not found: {html_path}")
        sys.exit(1)
        
    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")
    slides = soup.find_all("div", class_=re.compile(r"slide-canvas"))

    print(f"============================================================")
    print(f"   ANTI-SLOP PRESENTATION: ZERO-COLON QUALITY AUDIT         ")
    print(f"============================================================")
    print(f"File: {os.path.abspath(html_path)}")
    print(f"Total slides detected: {len(slides)}\n")

    total_violations = 0

    for i, slide in enumerate(slides, 1):
        slide_id = slide.get("id", f"slide-{i}")
        colons = []
        for tag in slide.find_all(["h1", "h2", "h3", "h4", "p", "div", "span", "strong", "li", "td", "th"]):
            if tag.string and ":" in tag.string:
                s = tag.string.strip()
                # Skip technical slide numbers like SLIDE 01 / 15 or system tags
                if not s.startswith("SLIDE") and not s.startswith("http:") and not s.startswith("https:"):
                    colons.append((tag.name, s))
            elif ":" in tag.get_text() and len(tag.find_all()) == 0:
                s = tag.get_text().strip()
                if not s.startswith("SLIDE") and not s.startswith("http:") and not s.startswith("https:"):
                    colons.append((tag.name, s))

        if colons:
            total_violations += len(colons)
            print(f"[FAIL] Slide {i:02d} ({slide_id}) -> {len(colons)} colon violation(s):")
            for tag_name, text in colons:
                print(f"       <{tag_name}>: \"{text}\"")
        else:
            print(f"[PASS] Slide {i:02d} ({slide_id}) -> 0 colons")

    print(f"\n------------------------------------------------------------")
    if total_violations == 0:
        print(f"[AUDIT SUCCESS] 100% CLEAN. 0 colons found across all {len(slides)} slides.")
        return 0
    else:
        print(f"[AUDIT FAILURE] Found {total_violations} colon violation(s). Fix before release.")
        return 1

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "index.html"
    code = audit_colons(target)
    sys.exit(code)
