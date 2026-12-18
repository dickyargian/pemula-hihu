# KNIME Workflow XML Architecture & File Standards

A complete technical breakdown of how KNIME Analytics Platform stores workflows, directory structures, nodes, connections, and annotations on disk.

---

## 1. Directory Anatomy of a KNIME Workflow

A KNIME workflow is stored as an uncompressed directory (or zipped as `.knwf`):

```
My_Workflow_Directory/
├── workflow.knime               # [CRITICAL] Root manifest defining nodes, connections, and layout
├── workflow-metadata.xml        # High-level metadata (description, author, tags, links)
├── workflowset.meta             # Legacy backwards-compatibility descriptor
├── workflow.svg                 # [AUTO-GENERATED] High-resolution vector map of canvas
├── .savedWithData               # Flag file indicating whether data tables are cached
├── .artifacts/                  # Modern KNIME 5.x JSON configuration representations
│   └── workflow-configuration.json
├── Node_Name (#1)/              # Subfolder for Node ID 1
│   ├── settings.xml             # Node configuration, parameters, and factory binding
│   └── (data files if executed)
└── Node_Name (#2)/              # Subfolder for Node ID 2
    └── settings.xml
```

---

## 2. Root Manifest: `workflow.knime`

The root XML document binds all nodes together with connections, coordinate bounding boxes, and canvas sticky note annotations.

### Key Configuration Blocks

```xml
<?xml version="1.0" encoding="UTF-8"?>
<config xmlns="http://www.knime.org/2008/09/XMLConfig" key="workflow.knime">
    <entry key="created_by" type="xstring" value="5.12.0.v202606180846"/>
    <entry key="version" type="xstring" value="5.1.0"/>
    <entry key="name" type="xstring" value="Workflow Title"/>
    <entry key="state" type="xstring" value="IDLE"/> <!-- IDLE, CONFIGURED, or EXECUTED -->

    <!-- 1. Annotations (Sticky Notes on Canvas) -->
    <config key="annotations">
        <config key="annotation_0">
            <entry key="text" type="xstring" value="&lt;p&gt;&lt;strong&gt;Title&lt;/strong&gt;&lt;/p&gt;"/>
            <entry key="contentType" type="xstring" value="text/html"/>
            <entry key="bgcolor" type="xint" value="16777215"/> <!-- Pure White -->
            <entry key="x-coordinate" type="xint" value="100"/>
            <entry key="y-coordinate" type="xint" value="100"/>
            <entry key="width" type="xint" value="250"/>
            <entry key="height" type="xint" value="350"/>
            <entry key="borderSize" type="xint" value="10"/>
            <entry key="borderColor" type="xint" value="16766976"/> <!-- Decimal RGB Color -->
        </config>
    </config>

    <!-- 2. Nodes Inventory -->
    <config key="nodes">
        <config key="node_1">
            <entry key="id" type="xint" value="1"/>
            <entry key="node_settings_file" type="xstring" value="CSV Reader (#1)/settings.xml"/>
            <entry key="node_is_meta" type="xboolean" value="false"/>
            <entry key="node_type" type="xstring" value="NativeNode"/>
            <config key="ui_settings">
                <config key="extrainfo.node.bounds">
                    <entry key="array-size" type="xint" value="4"/>
                    <entry key="0" type="xint" value="150"/> <!-- X coordinate -->
                    <entry key="1" type="xint" value="200"/> <!-- Y coordinate -->
                    <entry key="2" type="xint" value="80"/>  <!-- Width -->
                    <entry key="3" type="xint" value="80"/>  <!-- Height -->
                </config>
            </config>
        </config>
    </config>

    <!-- 3. Port Connections -->
    <config key="connections">
        <config key="connection_0">
            <entry key="sourceID" type="xint" value="1"/> <!-- Source Node ID -->
            <entry key="destID" type="xint" value="2"/>   <!-- Destination Node ID -->
            <entry key="sourcePort" type="xint" value="1"/> <!-- 1-based port index -->
            <entry key="destPort" type="xint" value="1"/>   <!-- 1-based port index -->
        </config>
    </config>
</config>
```

---

## 3. Node Configuration: `settings.xml`

Each node directory has a `settings.xml` defining its algorithmic parameters, ports, and metadata:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<config xmlns="http://www.knime.org/2008/09/XMLConfig" key="settings.xml">
    <entry key="node_file" type="xstring" value="settings.xml"/>
    
    <!-- Model Parameter Space -->
    <config key="model">
        <entry key="classifyColumn" type="xstring" value="target_class"/>
        <entry key="splitQualityMeasure" type="xstring" value="Gini index"/>
    </config>

    <!-- Node Canvas Annotation (Text Below the Node) -->
    <config key="nodeAnnotation">
        <entry key="text" type="xstring" value="Train Model"/>
    </config>

    <!-- Essential Runtime Bindings -->
    <entry key="state" type="xstring" value="CONFIGURED"/>
    <entry key="factory" type="xstring" value="org.knime.base.node.mine.decisiontree2.learner2.DecisionTreeLearnerNodeFactory3"/>
    <entry key="node-name" type="xstring" value="Decision Tree Learner"/>
    <entry key="node-bundle-symbolic-name" type="xstring" value="org.knime.base"/>

    <!-- Port Allocations -->
    <config key="ports">
        <config key="port_1">
            <entry key="index" type="xint" value="1"/>
            <entry key="port_dir_location" type="xstring" isnull="true" value=""/>
        </config>
    </config>
</config>
```

---

## 4. Port Color & Data Type Standards

KNIME uses color-coded port shapes to prevent invalid connections:

| Shape | Color | Data Representation | Permitted Connections |
|---|---|---|---|
| **Triangle** | **Black** | Standard In-Memory Data Table (`BufferedDataTable`) | Can only connect to black triangle input ports |
| **Square** | **Dark Blue** | PMML / Predictive Model Object | Connects Learner output to Predictor model input |
| **Square** | **Red / Burgundy** | Database Connection (JDBC / SQL session) | Connects DB Connector to DB Query/Reader |
| **Circle** | **Red** | Open File System Connection (Path / Remote FS) | Connects to file-handling nodes |
| **Small Circle (Top)** | **Red / Gray** | Flow Variable Port (Dynamically passed parameters) | Can be connected to any node to overwrite settings |

