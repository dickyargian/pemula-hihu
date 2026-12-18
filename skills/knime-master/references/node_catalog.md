# KNIME Node Catalog & Factory Reference

Comprehensive reference of core nodes in KNIME Analytics Platform (Base, Data Manipulation, Machine Learning, Scoring, and Visualization).

---

## 1. Data Ingestion & I/O

| Node Name | Factory Identifier | Input Ports | Output Ports | Typical Use Cases |
|---|---|---|---|---|
| **CSV Reader** | `org.knime.base.node.io.filehandling.csv.reader.CSVTableReaderNodeFactory` | None (or FS Connection) | Port 1: Data Table | Read CSV/TSV/delimited text files |
| **Excel Reader** | `org.knime.ext.poi3.node.io.filehandling.excel.reader.ExcelTableReaderNodeFactory` | None (or FS Connection) | Port 1: Data Table | Read .xlsx / .xls spreadsheets |
| **Table Reader** | `org.knime.base.node.io.filehandling.table.reader.KnimeTableReaderNodeFactory` | None (or FS Connection) | Port 1: Data Table | Read native KNIME `.table` format |
| **CSV Writer** | `org.knime.base.node.io.filehandling.csv.writer.CSVWriterNodeFactory` | Port 1: Data Table | None | Export processed dataset to CSV |

---

## 2. Preprocessing, Cleaning & Transformation

| Node Name | Factory Identifier | Input Ports | Output Ports | Description |
|---|---|---|---|---|
| **Missing Value** | `org.knime.base.node.preproc.pmml.missingval.compute.MissingValueHandlerNodeFactory` | Port 1: Data Table | Port 1: Cleaned Table<br/>Port 2: PMML Model | Impute numeric (mean/median/min/max) and string (mode/fixed) missing values |
| **Column Filter** | `org.knime.base.node.preproc.filter.column.DataColumnSpecFilterNodeFactory` | Port 1: Data Table | Port 1: Filtered Table | Keep or drop specified columns |
| **Row Filter** | `org.knime.base.node.preproc.filter.row.RowFilterNodeFactory` | Port 1: Data Table | Port 1: Filtered Table | Filter rows by attribute value, pattern, or threshold |
| **Duplicate Row Filter** | `org.knime.base.node.preproc.duplicates.DuplicateRowFilterNodeFactory` | Port 1: Data Table | Port 1: Unique rows<br/>Port 2: Duplicates | Remove identical or key-based duplicated rows |
| **Normalizer** | `org.knime.base.node.preproc.normalize3.NormalizerNodeFactory` | Port 1: Data Table | Port 1: Normalized Table<br/>Port 2: Normalizer Model | Min-Max scaling, Z-score standardization |
| **Normalizer (Apply)** | `org.knime.base.node.preproc.normalize3.NormalizerApplyNodeFactory` | Port 1: Normalizer Model<br/>Port 2: Data Table | Port 1: Normalized Table | Apply training normalization parameters to test data |
| **Number to String** | `org.knime.base.node.preproc.colconvert.numbertostring.NumberToStringNodeFactory` | Port 1: Data Table | Port 1: Converted Table | Cast numeric codes (e.g. 0/1) to nominal/string classes |
| **String Manipulation** | `org.knime.base.node.preproc.stringmanipulation.StringManipulationNodeFactory` | Port 1: Data Table | Port 1: Transformed Table | Strip whitespace, lowercase, substring, regex replace |
| **Math Formula** | `org.knime.ext.jep.JEPNodeFactory` | Port 1: Data Table | Port 1: Computed Table | Apply arithmetic expressions, logarithmic transforms |

---

## 3. Data Splitting & Resampling

| Node Name | Factory Identifier | Input Ports | Output Ports | Description |
|---|---|---|---|---|
| **Partitioning** | `org.knime.base.node.preproc.partition.PartitionNodeFactory` | Port 1: Data Table | Port 1: Train Partition (e.g. 80%)<br/>Port 2: Test Partition (e.g. 20%) | Relative or absolute split; Random, Linear, or Stratified sampling |
| **Equal Size Sampling** | `org.knime.base.node.preproc.sample.EqualSizeSamplingNodeFactory` | Port 1: Data Table | Port 1: Balanced Table | Downsample majority class to match minority class |

---

## 4. Machine Learning & Predictive Modeling

| Node Name | Factory Identifier | Input Ports | Output Ports | Algorithm Family |
|---|---|---|---|---|
| **Decision Tree Learner** | `org.knime.base.node.mine.decisiontree2.learner2.DecisionTreeLearnerNodeFactory3` | Port 1: Train Table | Port 1: Decision Tree Model (Blue PMML) | Supervised Classification (Gini / Gain Ratio) |
| **Decision Tree Predictor** | `org.knime.base.node.mine.decisiontree2.predictor2.DecTreePredictorNodeFactory` | Port 1: Model<br/>Port 2: Test Table | Port 1: Classified Table with `Prediction (target)` | Classification Inference |
| **Random Forest Learner** | `org.knime.base.node.mine.treeensemble2.node.randomforest.learner.classification.RandomForestClassificationLearnerNodeFactory2` | Port 1: Train Table | Port 1: RF Model (Blue) | Ensemble Classification (Bagging + Feature Subspacing) |
| **Random Forest Predictor** | `org.knime.base.node.mine.treeensemble2.node.randomforest.predictor.classification.RandomForestClassificationPredictorNodeFactory2` | Port 1: Model<br/>Port 2: Test Table | Port 1: Prediction Table | Ensemble Inference |
| **Logistic Regression Learner** | `org.knime.base.node.mine.regression.logistic.learner4.LogRegLearnerNodeFactory4` | Port 1: Train Table | Port 1: Logistic Regression Model | Generalized Linear Models (Binary/Multinomial) |
| **Logistic Regression Predictor** | `org.knime.base.node.mine.regression.logistic.predictor.LogRegPredictorNodeFactory2` | Port 1: Model<br/>Port 2: Test Table | Port 1: Prediction Table | Classification Inference |
| **k-Means** | `org.knime.base.node.mine.cluster.kmeans.ClusterNodeFactory2` | Port 1: Data Table | Port 1: Clustered Table<br/>Port 2: Cluster Prototypes | Unsupervised Clustering (Distance-based) |

---

## 5. Scoring & Performance Evaluation

| Node Name | Factory Identifier | Input Ports | Output Ports | Metrics Generated |
|---|---|---|---|---|
| **Scorer** | `org.knime.base.node.mine.scorer.accuracy.AccuracyScorer2NodeFactory` | Port 1: Prediction Table | Port 1: Confusion Matrix<br/>Port 2: Class Statistics | Accuracy, Error, Precision, Recall, F-Score, Cohen's Kappa |
| **Numeric Scorer** | `org.knime.base.node.mine.scorer.numeric.NumericScorerNodeFactory` | Port 1: Prediction Table | Port 1: Numeric Statistics | R², Mean Squared Error (MSE), RMSE, Mean Absolute Error (MAE) |
| **ROC Curve** | `org.knime.base.node.viz.roc.ROCCurveNodeFactory` | Port 1: Prediction Table | Port 1: Interactive ROC View | AUC (Area Under Curve), Sensitivity, Specificity curve |

---

## 6. Exploratory Data Analysis & Visualization

| Node Name | Factory Identifier | Input Ports | Output Ports | Output Visual |
|---|---|---|---|---|
| **Statistics** | `org.knime.base.node.stats.viz.extended.ExtendedStatisticsNodeFactory` | Port 1: Data Table | Port 1: Summary Table<br/>Port 2: Nominal Stats<br/>Port 3: Occurrences | Mean, median, std dev, skewness, kurtosis, histogram previews |
| **Scatter Plot** | `org.knime.base.views.node.scatterplot.ScatterPlotNodeFactory` | Port 1: Data Table | Port 1: Data View | 2D Bivariate correlation plot |
| **Bar Chart** | `org.knime.base.views.node.barchart.BarChartNodeFactory` | Port 1: Data Table | Port 1: Data View | Categorical frequency distribution |
| **Box Plot** | `org.knime.base.views.node.boxplot.BoxPlotNodeFactory` | Port 1: Data Table | Port 1: Data View | Quartiles, IQR, and outlier visualization |
| **Color Manager** | `org.knime.base.node.viz.property.color.ColorManager2NodeFactory` | Port 1: Data Table | Port 1: Colored Table<br/>Port 2: Color Model | Assign palette colors by class for all visual nodes |

