# Writing nodes and plugins

You can add your own nodes to Meshroom with a plugin.
A node is a Python class that describes its inputs and outputs, and what it computes.

## Plugin folder

A plugin is a folder with a `meshroom` sub-folder.
Meshroom loads the nodes and the templates it finds there.

```text
myPlugin/                    plugin root folder
├── meshroom/                nodes and pipelines
│   ├── myNodes/             a set of nodes (a Python package)
│   │   ├── __init__.py
│   │   ├── NodeA.py
│   │   └── NodeB.py
│   ├── myTemplate1.mgt      pipeline templates
│   └── myTemplate2.mgt
├── pyproject.toml           optional: name, version, dependencies, environment
├── venv/                    optional: Python environment used to compute the nodes
└── ...                      your own code, any structure
```

- Name each node file like its class, in UpperCamelCase: `NodeA.py` contains `class NodeA`.
- Load the plugin with the `MESHROOM_PLUGINS_PATH` environment variable, or copy it in the `plugins` folder of Meshroom.
  See {doc}`/user-guide/plugins`.
- While you develop, use `Ctrl+Shift+R` in Meshroom to reload the code of the nodes without restarting.

## Python node

Inherit from `desc.Node` and write the computation in `process`.

```python
from meshroom.core import desc


class GenerateFile(desc.Node):
    """Write a text file. This text is the documentation of the node."""

    category = "Custom"

    inputs = [
        desc.File(name="input", label="Input", description="File to read.", value=""),
        desc.IntParam(name="count", label="Count", description="Number of lines.", value=1, range=(1, 100, 1)),
    ]
    outputs = [
        desc.File(name="output", label="Output", description="Written file.", value="{nodeCacheFolder}/out.txt"),
    ]

    def process(self, node):
        with open(node.output.value, "w") as f:
            for i in range(node.count.value):
                f.write(f"{node.input.value}\n")
```

- `{nodeCacheFolder}` is replaced by the cache folder of the node.
- The docstring of the class is shown in the **Documentation** tab of the Node Editor.
- An output with `value=None` is computed by the node: set it in `process`, for example `node.result.value = 42`.

## Command line node

Inherit from `desc.CommandLineNode` to run a program.

```python
from meshroom.core import desc


class MyTool(desc.CommandLineNode):
    commandLine = "mytool {allParams}"

    inputs = [
        desc.File(name="input", label="Input", description="", value=""),
        desc.IntParam(name="quality", label="Quality", description="", value=5, range=(1, 10, 1)),
    ]
    outputs = [
        desc.File(name="output", label="Output", description="", value="{nodeCacheFolder}/out.txt"),
    ]
```

- `{allParams}` adds all the attributes as `--name value`.
- `{nameValue}` adds the value of one attribute, for example `{inputValue}`.

The {doc}`meshroom_newNodeType </command-line/newNodeType>` tool creates a first version of the file from the help of the program.

## Other node types

| Base class | Use it for |
|---|---|
| `desc.InitNode` | Nodes that only hold inputs, such as images or files. Add `desc.InputNode` and write an `initialize` method to fill them from the command line (`meshroom_batch -i`) or from drag and drop. |
| `desc.OutputNode` | Nodes that export the results of a pipeline. List the inputs that `meshroom_batch -o` can set in `outputAttributes`. |
| `desc.InlineNode` | Small computations without files, such as building a path. They run inside the nodes that use them, with no cache folder, log or farm job. |

:::{dropdown} Example: input node

```python
from meshroom.core import desc


class MyInput(desc.InitNode, desc.InputNode):
    category = "Custom"
    inputs = [
        desc.File(name="file", label="File", description="", value=""),
    ]

    def initialize(self, node, inputs, recursiveInputs):
        if inputs:
            node.file.value = inputs[0]
```
:::

:::{dropdown} Example: output node

```python
from meshroom.core import desc


class ExportResults(desc.Node, desc.OutputNode):
    outputAttributes = ["outputFolder", "exportLabel"]

    inputs = [
        desc.File(name="outputFolder", label="Output Folder", description="", value=""),
        desc.StringParam(name="exportLabel", label="Export Label", description="", value="results"),
    ]
```

With this node, `meshroom_batch` accepts:

- `-o /path/to/results` for all the output nodes
- `-o ExportResults_1=/path/to/results` for one node
- `-o ExportResults_1.exportLabel=final` for one setting of one node
- `-o ExportResults:exportLabel=final` for one setting of all the nodes of this type
:::

:::{dropdown} Example: inline node

```python
import os
from meshroom.core import desc


class GetBaseName(desc.InlineNode):
    inputs = [
        desc.File(name="path", label="Path", description="", value=""),
    ]
    outputs = [
        desc.StringParam(name="baseName", label="Base Name", description="", value=None),
    ]

    def process(self, node):
        node.baseName.value = os.path.basename(node.path.value)
```
:::

## Attributes

| Type | Value |
|---|---|
| `BoolParam` | True or false. |
| `IntParam`, `FloatParam` | A number. `range=(min, max, step)` sets the limits of the slider. |
| `StringParam` | A text. |
| `File` | A file or folder path. |
| `ChoiceParam` | One value from `values=[...]`, or several with `exclusive=False`. |
| `ColorParam` | An RGBA color. |
| `PushButtonParam` | A button in the Node Editor, with no value. |
| `ListAttribute` | A list of elements of the same type, set by `elementDesc`. |
| `GroupAttribute` | A group of attributes, set by `items`. |
| `Size2d`, `Vec2d` | Two numbers: width and height, or x and y. |
| `Point2d`, `Line2d`, `Rectangle`, `Circle`, `ShapeList` | Shapes drawn in the Image Viewer. |

Common options of all the attributes:

- `name`, `label`, `description`: the name used in scripts, the name shown in the Node Editor, and its tooltip.
- `advanced=True`: hide the attribute by default.
- `enabled`: a function that enables or disables the attribute, from the value of other attributes.
- `invalidate=False`: the attribute does not change the result, so it does not change the {doc}`unique id </user-guide/nodes>` of the node.
- `keyable=True`: the attribute can have a different value for each image.

## Node properties

| Property | What it does | Default |
|---|---|---|
| `category` | Category in the node menu. Use `/` for sub-menus, for example `"Custom/Images"`. | `"Other"` |
| `cpu`, `gpu`, `ram` | Resources the node needs: `desc.Level.NONE`, `NORMAL`, `INTENSIVE` or `EXTREME`. Render farms use them to pick the right computer. Can be a function of the node. | `NORMAL` (`NONE` for `gpu`) |
| `size` | Number of items the node processes, to split it into chunks. | 1 |
| `parallelization` | How many items each chunk processes. | No chunks |

## Chunks

To split a node into chunks, set `size` and `parallelization`.
Each chunk receives a range of items.

```python
class MyParallelNode(desc.Node):
    size = desc.DynamicNodeSize("inputList")              # one item per element of the list
    parallelization = desc.Parallelization(blockSize=10)  # 10 items per chunk

    def processChunk(self, chunk):
        start, end = chunk.range.start, chunk.range.end
        ...
```

For a command line node, `commandLineRange` adds the range to the command line:

```python
class MyParallelTool(desc.CommandLineNode):
    commandLine = "mytool {allParams}"
    commandLineRange = "--rangeStart {rangeStart} --rangeSize {rangeBlockSize}"
    size = desc.DynamicNodeSize("input")
    parallelization = desc.Parallelization(blockSize=40)
```

`size` can be `desc.StaticNodeSize(n)`, `desc.DynamicNodeSize("attribute")`, `desc.MultiDynamicNodeSize([...])`, or a function of the node.

## Dependencies and environment

If your nodes need Python packages, list them in `pyproject.toml`.
When the plugin is installed with the Plugin Manager, Meshroom creates a `venv` in the plugin folder and installs them.
For a plugin loaded from a folder, create the `venv` yourself.
Meshroom computes the nodes of the plugin with this environment.

```toml
[project]
name = "myPlugin"
version = "1.0.0"
description = "What the plugin does."
dependencies = ["numpy"]

[tool.meshroom]
publisher = "myStudio"
requirements = "NVIDIA GPU with 8 GB of memory"   # only displayed
env = [
    { key = "MY_VAR", type = "string", value = "myValue" },
    { key = "MY_MODELS", type = "path", value = "models" },   # relative to the plugin folder
]

[[tool.meshroom.assets]]   # files downloaded when the plugin is installed
name = "myWeights"
category = "model"
url = "https://example.com/weights.pt"
path = "models/weights.pt"
sha256 = "..."
```

All the fields are optional.
Older plugins can use a `meshroom/config.json` file instead, with the same `env` entries.

## Templates

Save a graph as a template with **File > Templates > Save As Template...** and put the `.mgt` file in the `meshroom` folder of your plugin.
The name, category, icon and description you give are stored in the header of the file:

```json
{
    "header": {
        "template": true,
        "templateInfo": {
            "label": "My Pipeline",
            "category": "Custom",
            "icon": "photo_camera",
            "description": "What the pipeline does."
        }
    }
}
```

The icon is the name of a [Material Icon](https://fonts.google.com/icons).
Check the result with `meshroom_info pipelines -n myTemplate`.

## More information

- [NODE_DEVELOPMENT.md](https://github.com/alicevision/Meshroom/blob/develop/NODE_DEVELOPMENT.md) and [INSTALL_PLUGINS.md](https://github.com/alicevision/Meshroom/blob/develop/INSTALL_PLUGINS.md) in the Meshroom repository.
- The nodes of the [AliceVision plugin](https://github.com/alicevision/AliceVision/tree/develop/meshroom/aliceVision) and of the [meshroomHub plugins](https://github.com/meshroomHub) are good examples.
