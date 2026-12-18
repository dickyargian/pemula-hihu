# Academic Deliverable Guide: The 2-Page KNIME PDF Standard

Guidelines for generating academic deliverables that strictly comply with university and LMS rubric requirements (e.g. 1 single PDF file with exactly 2 pages).

---

## Page Budget & Layout Discipline

The deliverable must strictly fit onto **exactly two A4 pages** without overflowing:

```
┌──────────────────────────────────────┐  ┌──────────────────────────────────────┐
│ PAGE 1: WORKFLOW ARCHITECTURE        │  │ PAGE 2: ANALYTICAL REPORT            │
│                                      │  │                                      │
│ • Header (Project Title, Author, ID) │  │ • Header (Report Title, Date)        │
│ • High-Resolution Canvas Screenshot  │  │ • 01 External Data Profile           │
│   (Crisp borders, unclipped nodes)   │  │ • 02 Methodological Rationale        │
│ • Workflow Sticky Notes per Phase    │  │ • 03 Testing Results & KPI Callouts  │
│ • Color-Coded Pipeline Legend        │  │ • 04 Strategic Implications          │
│ • Footer (Platform Info & Page 1)    │  │ • Footer (Platform Info & Page 2)    │
└──────────────────────────────────────┘  └──────────────────────────────────────┘
```

---

## Detailed Content Breakdown for Page 2

### 1. External Data Profile
- **Data Source**: Canonical public repository URL / official publisher (Kaggle, UCI ML, World Bank).
- **Dimensions**: Total record count (observations) and feature dimensionality (attributes).
- **Feature Composition**: Split between numeric (integer, continuous) and categorical variables.
- **Data Quality & Imputation**: Preprocessing treatment for missing values and outliers in KNIME (`Missing Value` node).

### 2. Methodological & Model Selection Rationale
- **Problem Formulation**: Precise definition (Binary/Multiclass Classification, Regression, or Clustering).
- **Algorithm Justification**:
  - Comparative advantages for this specific data structure (e.g., *Decision Tree* chosen for invariant non-linear feature handling and full auditability).
  - Train/Test partitioning strategy (e.g., stratified 80:20 split) preventing data leakage and class imbalance artifacts.

### 3. Empirical Results & Performance
- **Primary KPIs**:
  - Overall Accuracy (%)
  - Precision (%)
  - Recall / Sensitivity (%)
  - F1-Score (%)
  - Cohen's Kappa Score
- **Confusion Matrix Contingency**:
  - True Positives (TP), True Negatives (TN), False Positives (FP), and False Negatives (FN).
  - Assessment of Type I vs. Type II error distributions.

### 4. Strategic Implications & Managerial Takeaways
- **Key Findings**: Identify features exhibiting highest Information Gain or Gini importance.
- **Actionable Interventions**: Translate empirical model outputs into operational business decisions rather than reciting statistics.

---

## Anti-Slop Formatting Checklist
- [x] Exactly 2 pages (Page 1 visual canvas, Page 2 analytical findings).
- [x] Zero colons in prominent headings (use typographic contrast or em-dashes).
- [x] Modern editorial typography (`Space Grotesk`, `Plus Jakarta Sans`, `JetBrains Mono`).
- [x] High-resolution vector/raster canvas render without blur or clipped ports.
- [x] Structured KPI cards rather than dense unformatted metric paragraphs.

