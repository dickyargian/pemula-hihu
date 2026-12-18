"""
KNIME Workflow Generator CLI
Generates production-grade, loadable KNIME workflow directories with
workflow.knime, settings.xml, node annotations, and colored sticky notes.
"""

import os
import sys
import argparse
from pathlib import Path

WORKFLOW_KNIME_TEMPLATE = """<?xml version="1.0" encoding="UTF-8"?>
<config xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/XMLConfig_2008_09.xsd" key="workflow.knime">
    <entry key="created_by" type="xstring" value="5.12.0.v202606180846"/>
    <entry key="created_by_nightly" type="xboolean" value="false"/>
    <entry key="version" type="xstring" value="5.1.0"/>
    <entry key="name" type="xstring" value="{workflow_name}"/>
    <config key="authorInformation">
        <entry key="authored-by" type="xstring" value="{author}"/>
        <entry key="authored-when" type="xstring" value="2026-11-11 12:00:00 +0700"/>
        <entry key="lastEdited-by" type="xstring" value="{author}"/>
        <entry key="lastEdited-when" type="xstring" value="2026-11-11 12:00:00 +0700"/>
    </config>
    <entry key="customDescription" type="xstring" value="{description}"/>
    <entry key="state" type="xstring" value="IDLE"/>
    <config key="workflow_credentials"/>
    <config key="annotations">
{annotations_xml}
    </config>
    <config key="nodes">
{nodes_xml}
    </config>
    <config key="connections">
{connections_xml}
    </config>
    <config key="workflow_editor_settings">
        <entry key="workflow.editor.snapToGrid" type="xboolean" value="true"/>
        <entry key="workflow.editor.ShowGrid" type="xboolean" value="true"/>
        <entry key="workflow.editor.gridX" type="xint" value="20"/>
        <entry key="workflow.editor.gridY" type="xint" value="20"/>
        <entry key="workflow.editor.zoomLevel" type="xdouble" value="1.0"/>
        <entry key="workflow.editor.curvedConnections" type="xboolean" value="true"/>
        <entry key="workflow.editor.connectionWidth" type="xint" value="2"/>
    </config>
</config>
"""

WORKFLOW_METADATA_TEMPLATE = """<?xml version="1.0" encoding="UTF-8"?>
<workflow-metadata content-type="text/plain" xmlns="http://www.knime.org/core/node/workflow/metadata/v1.0">
    <last-modified>2026-11-11T12:00:00.000+07:00</last-modified>
    <description>{description}</description>
    <tags>
        <tag>data-science</tag>
        <tag>machine-learning</tag>
        <tag>knime-master</tag>
    </tags>
</workflow-metadata>
"""

def generate_classification_pipeline(target_dir: Path, workflow_name: str, csv_path: str, target_col: str):
    target_dir.mkdir(parents=True, exist_ok=True)
    
    # 1. Annotations XML (Sticky Notes)
    annotations = [
        {"id": 0, "title": "Data Ingestion", "desc": "Load dataset from external source", "x": 100, "y": 180, "w": 200, "h": 320, "color": 16766976}, # Yellow/amber
        {"id": 1, "title": "Preprocessing & Cleaning", "desc": "Impute missing values and filter columns", "x": 330, "y": 180, "w": 380, "h": 320, "color": 14737632}, # Gray/slate
        {"id": 2, "title": "Model Training", "desc": "Partition 80:20 & Decision Tree Learner", "x": 740, "y": 180, "w": 380, "h": 320, "color": 13166130}, # Blue
        {"id": 3, "title": "Evaluation & Visuals", "desc": "Model evaluation via Scorer & Scatter Plot", "x": 1150, "y": 180, "w": 360, "h": 320, "color": 3978315}   # Teal/Cyan
    ]
    
    ann_xml_pieces = []
    for ann in annotations:
        text_html = f"&lt;p&gt;&lt;strong&gt;{ann['title']}&lt;/strong&gt;&lt;/p&gt;&lt;p&gt;{ann['desc']}&lt;/p&gt;"
        piece = f"""        <config key="annotation_{ann['id']}">
            <entry key="text" type="xstring" value="{text_html}"/>
            <entry key="contentType" type="xstring" value="text/html"/>
            <entry key="bgcolor" type="xint" value="16777215"/>
            <entry key="x-coordinate" type="xint" value="{ann['x']}"/>
            <entry key="y-coordinate" type="xint" value="{ann['y']}"/>
            <entry key="width" type="xint" value="{ann['w']}"/>
            <entry key="height" type="xint" value="{ann['h']}"/>
            <entry key="alignment" type="xstring" value="LEFT"/>
            <entry key="borderSize" type="xint" value="10"/>
            <entry key="borderColor" type="xint" value="{ann['color']}"/>
            <entry key="defFontSize" type="xint" value="-1"/>
            <entry key="annotation-version" type="xint" value="20230412"/>
            <config key="styles"/>
        </config>"""
        ann_xml_pieces.append(piece)
    annotations_xml = "\n".join(ann_xml_pieces)

    # 2. Node definitions
    nodes = [
        {"id": 1, "name": "CSV Reader", "folder": "CSV Reader (#1)", "x": 160, "y": 340, "w": 80, "h": 80,
         "factory": "org.knime.base.node.io.filehandling.csv.reader.CSVTableReaderNodeFactory",
         "settings": f"""<?xml version="1.0" encoding="UTF-8"?>
<config xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/XMLConfig_2008_09.xsd" key="settings.xml">
    <entry key="node_file" type="xstring" value="settings.xml"/>
    <config key="model">
        <config key="settings">
            <config key="file_selection">
                <config key="path">
                    <entry key="location_present" type="xboolean" value="true"/>
                    <entry key="file_system_type" type="xstring" value="LOCAL"/>
                    <entry key="path" type="xstring" value="{csv_path}"/>
                </config>
            </config>
            <entry key="has_column_header" type="xboolean" value="true"/>
            <entry key="has_row_id" type="xboolean" value="false"/>
        </config>
    </config>
    <config key="nodeAnnotation">
        <entry key="text" type="xstring" value="Load Dataset"/>
    </config>
    <entry key="factory" type="xstring" value="org.knime.base.node.io.filehandling.csv.reader.CSVTableReaderNodeFactory"/>
    <entry key="node-name" type="xstring" value="CSV Reader"/>
    <entry key="state" type="xstring" value="IDLE"/>
</config>"""
        },
        {"id": 2, "name": "Missing Value", "folder": "Missing Value (#2)", "x": 390, "y": 340, "w": 80, "h": 80,
         "factory": "org.knime.base.node.preproc.pmml.missingval.compute.MissingValueHandlerNodeFactory",
         "settings": """<?xml version="1.0" encoding="UTF-8"?>
<config xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/XMLConfig_2008_09.xsd" key="settings.xml">
    <entry key="node_file" type="xstring" value="settings.xml"/>
    <config key="model"/>
    <config key="nodeAnnotation">
        <entry key="text" type="xstring" value="Impute Missings"/>
    </config>
    <entry key="factory" type="xstring" value="org.knime.base.node.preproc.pmml.missingval.compute.MissingValueHandlerNodeFactory"/>
    <entry key="node-name" type="xstring" value="Missing Value"/>
    <entry key="state" type="xstring" value="IDLE"/>
</config>"""
        },
        {"id": 3, "name": "Column Filter", "folder": "Column Filter (#3)", "x": 560, "y": 340, "w": 80, "h": 80,
         "factory": "org.knime.base.node.preproc.filter.column.DataColumnSpecFilterNodeFactory",
         "settings": """<?xml version="1.0" encoding="UTF-8"?>
<config xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/XMLConfig_2008_09.xsd" key="settings.xml">
    <entry key="node_file" type="xstring" value="settings.xml"/>
    <config key="model"/>
    <config key="nodeAnnotation">
        <entry key="text" type="xstring" value="Filter Columns"/>
    </config>
    <entry key="factory" type="xstring" value="org.knime.base.node.preproc.filter.column.DataColumnSpecFilterNodeFactory"/>
    <entry key="node-name" type="xstring" value="Column Filter"/>
    <entry key="state" type="xstring" value="IDLE"/>
</config>"""
        },
        {"id": 4, "name": "Partitioning", "folder": "Partitioning (#4)", "x": 780, "y": 340, "w": 80, "h": 80,
         "factory": "org.knime.base.node.preproc.partition.PartitionNodeFactory",
         "settings": f"""<?xml version="1.0" encoding="UTF-8"?>
<config xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/XMLConfig_2008_09.xsd" key="settings.xml">
    <entry key="node_file" type="xstring" value="settings.xml"/>
    <config key="model">
        <entry key="method" type="xstring" value="Relative"/>
        <entry key="samplingMethod" type="xstring" value="Stratified"/>
        <entry key="fraction" type="xdouble" value="0.8"/>
        <entry key="class_column" type="xstring" value="{target_col}"/>
    </config>
    <config key="nodeAnnotation">
        <entry key="text" type="xstring" value="80% Train / 20% Test"/>
    </config>
    <entry key="factory" type="xstring" value="org.knime.base.node.preproc.partition.PartitionNodeFactory"/>
    <entry key="node-name" type="xstring" value="Partitioning"/>
    <entry key="state" type="xstring" value="IDLE"/>
</config>"""
        },
        {"id": 5, "name": "Decision Tree Learner", "folder": "Decision Tree Learner (#5)", "x": 960, "y": 280, "w": 80, "h": 80,
         "factory": "org.knime.base.node.mine.decisiontree2.learner2.DecisionTreeLearnerNodeFactory3",
         "settings": f"""<?xml version="1.0" encoding="UTF-8"?>
<config xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/XMLConfig_2008_09.xsd" key="settings.xml">
    <entry key="node_file" type="xstring" value="settings.xml"/>
    <config key="model">
        <entry key="classifyColumn" type="xstring" value="{target_col}"/>
        <entry key="splitQualityMeasure" type="xstring" value="Gini index"/>
    </config>
    <config key="nodeAnnotation">
        <entry key="text" type="xstring" value="Train Model"/>
    </config>
    <entry key="factory" type="xstring" value="org.knime.base.node.mine.decisiontree2.learner2.DecisionTreeLearnerNodeFactory3"/>
    <entry key="node-name" type="xstring" value="Decision Tree Learner"/>
    <entry key="state" type="xstring" value="IDLE"/>
</config>"""
        },
        {"id": 6, "name": "Decision Tree Predictor", "folder": "Decision Tree Predictor (#6)", "x": 1050, "y": 420, "w": 80, "h": 80,
         "factory": "org.knime.base.node.mine.decisiontree2.predictor2.DecTreePredictorNodeFactory",
         "settings": f"""<?xml version="1.0" encoding="UTF-8"?>
<config xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/XMLConfig_2008_09.xsd" key="settings.xml">
    <entry key="node_file" type="xstring" value="settings.xml"/>
    <config key="model">
        <entry key="prediction column name" type="xstring" value="Prediction ({target_col})"/>
    </config>
    <config key="nodeAnnotation">
        <entry key="text" type="xstring" value="Predict Test Set"/>
    </config>
    <entry key="factory" type="xstring" value="org.knime.base.node.mine.decisiontree2.predictor2.DecTreePredictorNodeFactory"/>
    <entry key="node-name" type="xstring" value="Decision Tree Predictor"/>
    <entry key="state" type="xstring" value="IDLE"/>
</config>"""
        },
        {"id": 7, "name": "Scorer", "folder": "Scorer (#7)", "x": 1240, "y": 420, "w": 80, "h": 80,
         "factory": "org.knime.base.node.mine.scorer.accuracy.AccuracyScorer2NodeFactory",
         "settings": f"""<?xml version="1.0" encoding="UTF-8"?>
<config xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/XMLConfig_2008_09.xsd" key="settings.xml">
    <entry key="node_file" type="xstring" value="settings.xml"/>
    <config key="model">
        <entry key="first" type="xstring" value="{target_col}"/>
        <entry key="second" type="xstring" value="Prediction ({target_col})"/>
    </config>
    <config key="nodeAnnotation">
        <entry key="text" type="xstring" value="Accuracy &amp; Confusion Matrix"/>
    </config>
    <entry key="factory" type="xstring" value="org.knime.base.node.mine.scorer.accuracy.AccuracyScorer2NodeFactory"/>
    <entry key="node-name" type="xstring" value="Scorer"/>
    <entry key="state" type="xstring" value="IDLE"/>
</config>"""
        }
    ]

    # Create subfolders and write settings.xml for each node
    nodes_xml_pieces = []
    for n in nodes:
        node_dir = target_dir / n["folder"]
        node_dir.mkdir(parents=True, exist_ok=True)
        (node_dir / "settings.xml").write_text(n["settings"], encoding="utf-8")

        piece = f"""        <config key="node_{n['id']}">
            <entry key="id" type="xint" value="{n['id']}"/>
            <entry key="node_settings_file" type="xstring" value="{n['folder']}/settings.xml"/>
            <entry key="node_is_meta" type="xboolean" value="false"/>
            <entry key="node_type" type="xstring" value="NativeNode"/>
            <entry key="ui_classname" type="xstring" value="org.knime.core.node.workflow.NodeUIInformation"/>
            <config key="ui_settings">
                <config key="extrainfo.node.bounds">
                    <entry key="array-size" type="xint" value="4"/>
                    <entry key="0" type="xint" value="{n['x']}"/>
                    <entry key="1" type="xint" value="{n['y']}"/>
                    <entry key="2" type="xint" value="{n['w']}"/>
                    <entry key="3" type="xint" value="{n['h']}"/>
                </config>
            </config>
        </config>"""
        nodes_xml_pieces.append(piece)
    nodes_xml = "\n".join(nodes_xml_pieces)

    # 3. Connection definitions
    connections = [
        {"src": 1, "dest": 2, "srcP": 1, "destP": 1}, # CSV -> Missing Value
        {"src": 2, "dest": 3, "srcP": 1, "destP": 1}, # Missing Value -> Column Filter
        {"src": 3, "dest": 4, "srcP": 1, "destP": 1}, # Column Filter -> Partitioning
        {"src": 4, "dest": 5, "srcP": 1, "destP": 1}, # Partitioning (Train) -> Decision Tree Learner
        {"src": 5, "dest": 6, "srcP": 1, "destP": 1}, # DT Model (Blue port) -> DT Predictor
        {"src": 4, "dest": 6, "srcP": 2, "destP": 2}, # Partitioning (Test) -> DT Predictor
        {"src": 6, "dest": 7, "srcP": 1, "destP": 1}, # DT Predictor -> Scorer
    ]

    conn_xml_pieces = []
    for idx, c in enumerate(connections):
        piece = f"""        <config key="connection_{idx}">
            <entry key="sourceID" type="xint" value="{c['src']}"/>
            <entry key="destID" type="xint" value="{c['dest']}"/>
            <entry key="sourcePort" type="xint" value="{c['srcP']}"/>
            <entry key="destPort" type="xint" value="{c['destP']}"/>
        </config>"""
        conn_xml_pieces.append(piece)
    connections_xml = "\n".join(conn_xml_pieces)

    # 4. Write workflow.knime and metadata
    full_wf_content = WORKFLOW_KNIME_TEMPLATE.format(
        workflow_name=workflow_name,
        author="Nafia / Antigravity Agent",
        description=f"Automated KNIME Workflow for {workflow_name}",
        annotations_xml=annotations_xml,
        nodes_xml=nodes_xml,
        connections_xml=connections_xml
    )
    (target_dir / "workflow.knime").write_text(full_wf_content, encoding="utf-8")
    (target_dir / "workflow-metadata.xml").write_text(
        WORKFLOW_METADATA_TEMPLATE.format(description=f"Predictive pipeline for {workflow_name}"),
        encoding="utf-8"
    )
    print(f"[SUCCESS] KNIME workflow generated at: {target_dir}")

def main():
    parser = argparse.ArgumentParser(description="Generate production-grade KNIME workflow directory.")
    parser.add_argument("--name", required=True, help="Name of workflow")
    parser.add_argument("--dest", required=True, help="Target destination directory")
    parser.add_argument("--csv", required=True, help="Path to input CSV data")
    parser.add_argument("--target", required=True, help="Target class column name")
    args = parser.parse_args()

    dest_path = Path(args.dest)
    generate_classification_pipeline(dest_path, args.name, args.csv, args.target)

if __name__ == "__main__":
    main()

