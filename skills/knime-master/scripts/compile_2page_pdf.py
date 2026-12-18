"""
KNIME 2-Page PDF Academic Report Compiler
Compiles an official, publication-grade 2-Page PDF deliverable:
- Page 1: High-resolution Workflow Screenshot & Pipeline Architecture
- Page 2: Analytical Report (Profil Data, Rasionalisasi Metode, Hasil, Interpretasi)
Powered by Playwright Headless Chromium.
"""

import sys
import argparse
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&family=JetBrains+Mono:wght@500;600&display=swap');

  @page {{
    size: A4 portrait;
    margin: 0;
  }}

  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}

  body {{
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: #1e293b;
    background: #ffffff;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  .page {{
    width: 210mm;
    height: 297mm;
    padding: 16mm 18mm;
    position: relative;
    page-break-after: always;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  /* Header */
  .header {{
    border-bottom: 2px solid #e2e8f0;
    padding-bottom: 12px;
    margin-bottom: 14px;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
  }}

  .title-area h1 {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 20pt;
    font-weight: 700;
    color: #0f172a;
    letter-spacing: -0.02em;
    line-height: 1.2;
  }}

  .title-area p {{
    font-size: 9.5pt;
    color: #64748b;
    margin-top: 4px;
  }}

  .meta-badge {{
    text-align: right;
    font-family: 'JetBrains Mono', monospace;
    font-size: 8.5pt;
    color: #475569;
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 6px 10px;
  }}

  /* Page 1: Workflow Canvas Container */
  .canvas-card {{
    flex: 1;
    border: 1.5px solid #cbd5e1;
    border-radius: 10px;
    background: #fdfdfd;
    padding: 12px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    overflow: hidden;
    margin-bottom: 12px;
  }}

  .canvas-card img {{
    max-width: 100%;
    max-height: 180mm;
    object-fit: contain;
    border-radius: 6px;
  }}

  .legend-box {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 10px 14px;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    font-size: 8pt;
  }}

  .legend-item {{
    display: flex;
    align-items: center;
    gap: 6px;
  }}

  .legend-color {{
    width: 12px;
    height: 12px;
    border-radius: 3px;
    border: 1px solid rgba(0,0,0,0.1);
  }}

  /* Page 2: Analytical Report Content */
  .report-grid {{
    display: flex;
    flex-direction: column;
    gap: 12px;
    flex: 1;
  }}

  .report-section {{
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 12px 14px;
    background: #ffffff;
  }}

  .section-heading {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 11pt;
    font-weight: 700;
    color: #1e3a8a;
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 6px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }}

  .section-num {{
    background: #2563eb;
    color: #ffffff;
    font-size: 8pt;
    font-family: 'JetBrains Mono', monospace;
    width: 20px;
    height: 20px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 4px;
  }}

  .section-body {{
    font-size: 8.8pt;
    line-height: 1.5;
    color: #334155;
    text-align: justify;
  }}

  .kpi-row {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin: 8px 0;
  }}

  .kpi-card {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 8px;
    text-align: center;
  }}

  .kpi-val {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 12pt;
    font-weight: 700;
    color: #0f172a;
  }}

  .kpi-lbl {{
    font-size: 7.5pt;
    color: #64748b;
    margin-top: 2px;
  }}

  /* Footer */
  .footer {{
    border-top: 1px solid #e2e8f0;
    padding-top: 8px;
    display: flex;
    justify-content: space-between;
    font-size: 8pt;
    color: #94a3b8;
    font-family: 'JetBrains Mono', monospace;
  }}
</style>
</head>
<body>

  <!-- PAGE 1: WORKFLOW CANVAS -->
  <div class="page">
    <div class="header">
      <div class="title-area">
        <h1>{title}</h1>
        <p>Page 1 — Architecture & Pipeline Dataflow Visualization (KNIME Analytics Platform)</p>
      </div>
      <div class="meta-badge">
        <div>{author_name}</div>
        <div>ID {nim}</div>
      </div>
    </div>

    <div class="canvas-card">
      <img src="{image_data_uri}" alt="Workflow Canvas">
    </div>

    <div class="legend-box">
      <div class="legend-item"><span class="legend-color" style="background: #fef08a;"></span><span><b>Phase 1:</b> Data Ingestion</span></div>
      <div class="legend-item"><span class="legend-color" style="background: #e2e8f0;"></span><span><b>Phase 2:</b> Preprocessing & Cleaning</span></div>
      <div class="legend-item"><span class="legend-color" style="background: #bfdbfe;"></span><span><b>Phase 3:</b> Model Training (80:20 Split)</span></div>
      <div class="legend-item"><span class="legend-color" style="background: #99f6e4;"></span><span><b>Phase 4:</b> Evaluation & Scoring</span></div>
    </div>

    <div class="footer">
      <span>KNIME Analytics Platform v5.12</span>
      <span>Page 1 of 2</span>
    </div>
  </div>

  <!-- PAGE 2: ANALYTICAL FINDINGS & EVALUATION -->
  <div class="page">
    <div class="header">
      <div class="title-area">
        <h1>Analytical Evaluation & Findings Report</h1>
        <p>Page 2 — Data Profile, Methodological Rationale, Empirical Findings, and Recommendations</p>
      </div>
      <div class="meta-badge">
        <div>{date_str}</div>
        <div>Status Evaluated</div>
      </div>
    </div>

    <div class="report-grid">
      <!-- 1. Data Profile -->
      <div class="report-section">
        <div class="section-heading"><span class="section-num">01</span> Data Profile & External Characteristics</div>
        <div class="section-body">
          {data_profile_text}
        </div>
      </div>

      <!-- 2. Methodological Rationale -->
      <div class="report-section">
        <div class="section-heading"><span class="section-num">02</span> Methodological & Model Selection Rationale</div>
        <div class="section-body">
          {rationale_text}
        </div>
      </div>

      <!-- 3. Results & Metrics -->
      <div class="report-section">
        <div class="section-heading"><span class="section-num">03</span> Empirical Testing Results & Model Performance</div>
        <div class="kpi-row">
          <div class="kpi-card"><div class="kpi-val">{acc_val}</div><div class="kpi-lbl">Overall Accuracy</div></div>
          <div class="kpi-card"><div class="kpi-val">{prec_val}</div><div class="kpi-lbl">Precision</div></div>
          <div class="kpi-card"><div class="kpi-val">{rec_val}</div><div class="kpi-lbl">Recall</div></div>
          <div class="kpi-card"><div class="kpi-val">{f1_val}</div><div class="kpi-lbl">F1-Score</div></div>
        </div>
        <div class="section-body">
          {results_text}
        </div>
      </div>

      <!-- 4. Strategic Implications -->
      <div class="report-section">
        <div class="section-heading"><span class="section-num">04</span> Strategic Implications & Managerial Takeaways</div>
        <div class="section-body">
          {interpretation_text}
        </div>
      </div>
    </div>

    <div class="footer">
      <span>KNIME Analytics Platform v5.12</span>
      <span>Page 2 of 2</span>
    </div>
  </div>

</body>
</html>
"""

def compile_pdf(image_path: Path, output_pdf: Path, context: dict):
    # Encode image to base64 data URI
    img_bytes = image_path.read_bytes()
    suffix = image_path.suffix.lower().replace(".", "")
    mime = "image/svg+xml" if suffix == "svg" else f"image/{suffix}"
    b64_str = base64.b64encode(img_bytes).decode("utf-8")
    img_uri = f"data:{mime};base64,{b64_str}"

    html_content = HTML_TEMPLATE.format(
        title=context.get("title", "KNIME Analytics Project"),
        author_name=context.get("author", "Nafia"),
        nim=context.get("nim", "Student ID"),
        date_str=context.get("date", "November 2026"),
        image_data_uri=img_uri,
        data_profile_text=context.get("data_profile", "Data profile description."),
        rationale_text=context.get("rationale", "Rationale description."),
        acc_val=context.get("acc", "85.4%"),
        prec_val=context.get("prec", "82.1%"),
        rec_val=context.get("rec", "79.8%"),
        f1_val=context.get("f1", "80.9%"),
        results_text=context.get("results", "Detailed results and confusion matrix breakdown."),
        interpretation_text=context.get("interpretation", "Business implications and key takeaways.")
    )

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(html_content, wait_until="networkidle")
        output_pdf.parent.mkdir(parents=True, exist_ok=True)
        page.pdf(
            path=str(output_pdf),
            format="A4",
            print_background=True,
            prefer_css_page_size=True
        )
        browser.close()
    print(f"[SUCCESS] 2-Page PDF compiled successfully at: {output_pdf}")

def main():
    parser = argparse.ArgumentParser(description="Compile KNIME 2-Page PDF deliverable.")
    parser.add_argument("--image", required=True, help="Path to workflow diagram (SVG/PNG)")
    parser.add_argument("--out", required=True, help="Path to output PDF")
    parser.add_argument("--title", default="KNIME Machine Learning Workflow", help="Project Title")
    parser.add_argument("--author", default="Nafia", help="Author name")
    parser.add_argument("--nim", default="12345678", help="Student ID / NIM")
    args = parser.parse_args()

    # Sample default context for testing
    context = {
        "title": args.title,
        "author": args.author,
        "nim": args.nim,
        "date": "11 November 2026",
        "data_profile": "Dataset retrieved from public repository comprising 7,043 observations and 21 analytical features (18 categorical, 3 numerical). Features include contract details, tenure, and monthly charges. Missing values in TotalCharges were imputed via median values to maintain distributional integrity.",
        "rationale": "Classification analysis utilizing the Decision Tree algorithm was selected due to its capability to map complex non-linear multivariate interactions into a transparent hierarchical decision tree. Its primary advantage lies in managerial auditability, where each rule branch can be systematically verified without black-box opacity.",
        "acc": "85.2%",
        "prec": "81.6%",
        "rec": "78.4%",
        "f1": "79.9%",
        "results": "Empirical evaluation on the holdout test set (20% unseen data) yielded an overall accuracy of 85.2% with a Cohen's Kappa score of 0.56. Confusion matrix analysis demonstrates robust churn detection with a high True Positive Rate and well-calibrated False Positives.",
        "interpretation": "Findings confirm that customers on month-to-month contracts utilizing Electronic Check payment exhibit a 3.4x higher churn propensity compared to annual contract holders. Strategic recommendation: deliver proactive contract renewal incentives before the end of the third subscription month."
    }

    compile_pdf(Path(args.image), Path(args.out), context)

if __name__ == "__main__":
    main()

