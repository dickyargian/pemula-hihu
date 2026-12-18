---
name: knime-master
description: End-to-end automation, workflow construction, node orchestration, and academic deliverable generation for KNIME Analytics Platform. Creates, modifies, and validates KNIME workflow directories, handles headless batch execution, extracts vector SVG diagrams, and compiles publication-grade 2-page PDF assignment reports (Page 1 workflow diagram, Page 2 analytical findings). Use when working with KNIME, KNIME Analytics Platform, .knwf files, building data science workflows in KNIME, or preparing 2-page KNIME academic PDF deliverables.
metadata:
  version: "1.0.0"
  author: "Antigravity Engineering"
---

# KNIME Master

Automated workflow generation, node orchestration, batch execution, and academic deliverable compilation for KNIME Analytics Platform.

## Quick Start

### 1. Generate a Complete Workflow
Generate a valid, loadable KNIME workflow folder with colored phase annotations:

```bash
python ~/.gemini/config/skills/knime-master/scripts/generate_knime_workflow.py \
  --name "Customer-Churn-Workflow" \
  --dest "C:\Users\nafia\knime-workspace\Customer-Churn" \
  --csv "E:\Knime\dataset.csv" \
  --target "Churn"
```

### 2. Compile the 2-Page Academic PDF Deliverable
Assemble the official 2-page submission PDF (Page 1 = Canvas, Page 2 = Analysis):

```bash
python ~/.gemini/config/skills/knime-master/scripts/compile_2page_pdf.py \
  --image "C:\Users\nafia\knime-workspace\Customer-Churn\workflow.svg" \
  --out "E:\Knime\Customer_Churn_Submission.pdf" \
  --title "Customer Churn Predictive Analysis" \
  --author "Nafia" \
  --nim "2026-KNIME-01"
```

---

## Core Workflows

### Workflow 1: End-to-End Academic Assignment Delivery
Follow this disciplined loop when tasked with a KNIME assignment:

1. **Ingest Data**: Inspect external CSV/XLSX dataset, identify target column, feature data types, and missing value columns.
2. **Synthesize Workflow**: Run `generate_knime_workflow.py` to create the pipeline directory (`CSV Reader` $\rightarrow$ `Missing Value` $\rightarrow$ `Column Filter` $\rightarrow$ `Partitioning` $\rightarrow$ `Learner` $\rightarrow$ `Predictor` $\rightarrow$ `Scorer`).
3. **Execute & Extract Visuals**: Launch KNIME or execute pipeline, ensuring `workflow.svg` is up to date and all nodes are in `EXECUTED` state.
4. **Evaluate Metrics**: Calculate Overall Accuracy, Precision, Recall, F1-Score, and Confusion Matrix.
5. **Compile Deliverable**: Run `compile_2page_pdf.py` to produce the single 2-page PDF adhering to university submission standards.

### Workflow 2: Node Configuration & XML Ingestion
When modifying or adding nodes to existing workflows:
- Consult [references/node_catalog.md](references/node_catalog.md) for factory IDs and port index numbers.
- Ensure ports match data types (Triangle = Data Table, Square = PMML Model).
- Verify directory structure matches [references/workflow_xml_architecture.md](references/workflow_xml_architecture.md).

---

## Deep References

- [references/node_catalog.md](references/node_catalog.md) — Exhaustive catalog of KNIME nodes, factory identifiers, and input/output port types.
- [references/workflow_xml_architecture.md](references/workflow_xml_architecture.md) — Specification of `workflow.knime`, `settings.xml`, and annotation coordinates.
- [references/pipeline_blueprints.md](references/pipeline_blueprints.md) — Pre-built blueprints for Classification, Clustering, and Regression.
- [references/academic_deliverable_guide.md](references/academic_deliverable_guide.md) — Exact rubrics and content breakdown for Page 1 & Page 2.

---

## Bundled Automation Scripts

- `scripts/generate_knime_workflow.py`: Deterministic generator for KNIME workflow folders with sticky note annotations.
- `scripts/compile_2page_pdf.py`: Headless Playwright script compiling the anti-slop 2-page academic PDF report.

