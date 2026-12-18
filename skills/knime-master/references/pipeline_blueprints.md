# KNIME Pipeline Blueprints & Solution Architectures

Standardized, reproducible pipeline patterns for academic projects and enterprise analytics tasks.

---

## Blueprint 1: Supervised Binary Classification (Customer Churn / Credit Risk)

```
[CSV Reader]
     │
     ▼
[Missing Value] (Mean for numericals, Mode for categoricals)
     │
     ▼
[Column Filter] (Drop row IDs, sensitive keys)
     │
     ▼
[Partitioning] (80% Train, 20% Test, Stratified on Target)
     ├── Port 1 (Train Table) ──► [Decision Tree Learner] ──┐ (Blue Model Port)
     │                                                      ▼
     └── Port 2 (Test Table)  ────────────────────────► [Decision Tree Predictor]
                                                                  │
                                                                  ▼
                                                              [Scorer]
                                                                  │
                                                                  ▼
                                                             [Bar Chart]
```

### Analytical Justification for Report
- **Why Partitioning with Stratified Sampling?** Avoids class imbalance distortion between train and test splits.
- **Why Decision Tree?** Complete interpretability; extracts white-box business rules easily translated into managerial action plans.
- **Key Metrics**: Accuracy, Precision, Recall, F1-Score, Cohen's Kappa, Confusion Matrix.

---

## Blueprint 2: Unsupervised Clustering & Customer Segmentation

```
[Excel / CSV Reader]
     │
     ▼
[Missing Value]
     │
     ▼
[Normalizer] (Z-Score or Min-Max scaling across all numerical features)
     │
     ▼
[k-Means] (k=3 or 4, Distance: Euclidean)
     ├── Port 1 (Clustered Data) ──► [Color Manager] ──► [Scatter Plot]
     │                                    │
     │                                    ▼
     │                                [GroupBy] (Aggregate averages per cluster)
     └── Port 2 (Cluster Centers / Prototypes)
```

### Analytical Justification for Report
- **Why Normalization?** Essential for distance-based clustering; prevents large-scale attributes (e.g. Income) from dominating smaller-scale attributes (e.g. Age).
- **Cluster Personas**: Transforming numeric centroids into clear business personas ("Budget Seekers", "High Rollers", "Loyalists").

---

## Blueprint 3: Continuous Numeric Regression & Forecasting

```
[CSV Reader]
     │
     ▼
[Missing Value]
     │
     ▼
[Normalizer]
     │
     ▼
[Partitioning] (80:20 Random split)
     ├── Port 1 (Train Table) ──► [Linear Regression Learner] ──┐ (Model Port)
     │                                                          ▼
     └── Port 2 (Test Table)  ────────────────────────► [Regression Predictor]
                                                                │
                                                                ▼
                                                         [Numeric Scorer]
                                                                │
                                                                ▼
                                                           [Line Plot]
```

### Analytical Justification for Report
- **Key Metrics**: $R^2$ (Coefficient of Determination), Mean Absolute Error (MAE), Root Mean Squared Error (RMSE).

