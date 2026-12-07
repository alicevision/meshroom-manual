# Node types

Every node inherits from one **base class**, that says how the node is computed.
It can also use **mixins**, that give it a special role in a pipeline: receiving the inputs, or exporting the outputs.

```python
from meshroom.core import desc

class MyNode(desc.Node):                          # base class only
class MyInput(desc.InitNode, desc.InputNode):     # base class + mixin
class MyExport(desc.Node, desc.OutputNode):       # base class + mixin
```

## Overview

**Base classes**: choose one.

| Class | Computed? | How | Has a cache folder, log and status? | Example |
|---|---|---|---|---|
| [`Node`](#node) | Yes | Python code, in a separate process | Yes | `CopyFiles` |
| [`CommandLineNode`](#commandlinenode) | Yes | An external program | Yes | `ComputeMeshroomScene` |
| [`AVCommandLineNode`](#avcommandlinenode) | Yes | An AliceVision program | Yes | `FeatureExtraction` |
| [`InitNode`](#initnode) | No | Only holds values | No | `InputFile` |
| [`InlineNode`](#inlinenode) | Yes, but not on its own | Python code, inside the nodes that use it | No | `PathJoin` |
| [`BackdropNode`](#backdropnode) | No | A frame in the Graph Editor | No | `Backdrop` |

**Mixins**: add one if needed.

| Mixin | Role | Example |
|---|---|---|
| [`InputNode`](#inputnode) | Receives the inputs given to the pipeline: `meshroom_batch -i`, `Meshroom -i`, drag and drop. | `CameraInit`, `InputFile` |
| [`OutputNode`](#outputnode) | Exports the results of the pipeline: `meshroom_batch -o`. | `CopyFiles` |

:::{note}
**`InitNode` and `InputNode` are different things.**

- `InitNode` is a **base class**: the node is never computed, it only holds values that other nodes read.
- `InputNode` is a **mixin**: the node receives the inputs of the pipeline.
  It can be computed or not.

For example, `InputFile` is an `InitNode` and an `InputNode`: it receives a file from `meshroom_batch -i` and is not computed.
`CameraInit` is an `AVCommandLineNode` and an `InputNode`: it receives the images, then runs an AliceVision program to read their metadata.
:::

## Base classes

### Node

A node computed by Python code.

```python
from meshroom.core import desc


class Blur(desc.Node):
    inputs = [
        desc.File(name="input", label="Image", description="", value=""),
        desc.IntParam(name="radius", label="Radius", description="", value=2, range=(1, 20, 1)),
    ]
    outputs = [
        desc.File(name="output", label="Blurred", description="", value="{nodeCacheFolder}/blurred.png"),
    ]

    def process(self, node):
        from PIL import Image, ImageFilter   # import heavy packages here
        image = Image.open(node.input.value)
        image.filter(ImageFilter.GaussianBlur(node.radius.value)).save(node.output.value)
```

- Write the computation in `process(self, node)`.
  `node` gives access to the attributes: `node.radius.value`.
- For a node split into chunks, write `processChunk(self, chunk)` instead, see {doc}`computation`.
- The node runs in a separate process, with the environment of its plugin, see {doc}`create-plugin`.
- Its log is what the code prints and logs.

### CommandLineNode

A node that runs an external program.

```python
from meshroom.core import desc


class Convert(desc.CommandLineNode):
    commandLine = "convert {inputValue} -resize {sizeValue}% {outputValue}"

    inputs = [
        desc.File(name="input", label="Image", description="", value=""),
        desc.IntParam(name="size", label="Size (%)", description="", value=50, range=(1, 200, 1), commandLineGroup=""),
    ]
    outputs = [
        desc.File(name="output", label="Output", description="", value="{nodeCacheFolder}/out.png", commandLineGroup=""),
    ]
```

`commandLine` is a template.
Meshroom replaces the names in braces before it runs the command:

| Name | Replaced by |
|---|---|
| `{allParams}` | All the attributes of the `allParams` group, as `--name value`. By default, all the attributes are in this group. |
| `{nameValue}` | The value of one attribute, for example `{inputValue}`. |
| `{nodeCacheFolder}` | The cache folder of the node. |
| `{uid}` | The unique id of the node. |
| `{nodeType}` | The type of the node. |
| `{nodeSourceCodeFolder}` | The folder of the node file, for example to run a script next to it. |

Set `commandLineGroup=""` on an attribute to leave it out of `{allParams}`.
`commandLine` can also be a function that receives the node and returns the command.

The output of the program is the log of the node.
The node fails if the program returns an error code.

### AVCommandLineNode

A `CommandLineNode` for AliceVision programs.
It adds the CPU and memory limits of the computer (or of the container) to the command line, as `--maxCores` and `--maxMemory`.
All the AliceVision nodes use it.

```python
class FeatureExtraction(desc.AVCommandLineNode):
    commandLine = "aliceVision_featureExtraction {allParams}"
```

### InitNode

A node that is never computed.
It holds values, for example a file path or a number, that other nodes read through edges.
It has no cache folder, no log and no status.

```python
from meshroom.core import desc


class InputThreshold(desc.InitNode):
    category = "Inputs"
    inputs = [
        desc.FloatParam(name="threshold", label="Threshold", description="", value=0.5, range=(0.0, 1.0, 0.01)),
    ]
```

Use it for the parameters shared by several nodes of a pipeline.
Add the `InputNode` mixin if the value must come from the command line or from drag and drop.

### InlineNode

A small computation that is not scheduled on its own.
Its `process` method runs inside each node that reads its outputs, just before this node computes.
It has no chunks, no status, no log, no cache folder and no farm job.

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

Rules:

- Keep it fast and simple: string or path manipulation, simple math.
- It must not write files, and must only use the current environment.
- Its outputs are not saved.
  In the interface, they are shown as soon as the nodes they read are computed.

Built-in examples: `PathJoin`, `StringJoin`, `GetParentFolder`, `FlattenFiles`.

### BackdropNode

The base class of the `Backdrop` node, a frame to organize the graph.
It is not computed and has no inputs or outputs.
You do not need to write new backdrop nodes.

## Mixins

### InputNode

A node with this mixin receives the inputs given to the pipeline:

- the files of `meshroom_batch -i` and `-I`,
- the files of `Meshroom -i` and `-I`,
- the files dropped on the node in the Graph Editor.

Write `initialize` to put these inputs in the attributes:

```python
from meshroom.core import desc


class InputFolder(desc.InitNode, desc.InputNode):
    category = "Inputs"
    inputs = [
        desc.File(name="folder", label="Folder", description="", value=""),
    ]

    def initialize(self, node, inputs, recursiveInputs):
        # inputs: files and folders given with -i
        # recursiveInputs: folders given with -I, to scan with their sub-folders
        if inputs:
            node.folder.value = inputs[0]
```

When a pipeline has several input nodes, `meshroom_batch -i NodeName=path` sends inputs to one of them.

`InputNode` also gives helpers to fill the attributes: `setAttributes(node, {...})`, `extendAttributes(node, {...})` for lists, and `resetAttributes(node, [...])`.

### OutputNode

A node with this mixin exports the results of the pipeline.
`meshroom_batch -o` and `Meshroom -o` set its output folder.
When a project is created from a template, its output nodes are only kept if an output is given, for example with `-o`.
In the interface, **File > Templates > Open Template** shows them.

List in `outputAttributes` the inputs that the command line can set.
`File` attributes in this list are the output folders.

```python
from meshroom.core import desc


class ExportResults(desc.Node, desc.OutputNode):
    outputAttributes = ["outputFolder", "exportLabel"]

    inputs = [
        desc.File(name="input", label="Input", description="", value=""),
        desc.File(name="outputFolder", label="Output Folder", description="", value=""),
        desc.StringParam(name="exportLabel", label="Export Label", description="", value="results"),
    ]

    def process(self, node):
        ...
```

With this node, `meshroom_batch` accepts:

| Option | Sets |
|---|---|
| `-o /path/to/results` | The output folder of all the output nodes. |
| `-o ExportResults_1=/path/to/results` | The output folder of one node. |
| `-o ExportResults_1.exportLabel=final` | One attribute of one node. |
| `-o ExportResults:exportLabel=final` | One attribute of all the nodes of this type. |

If `outputAttributes` is not set, the attribute named by `outputAttribute` (default: `output`) is used.

## Graph inputs and outputs

The built-in `GraphInput` and `GraphOutput` nodes expose attributes of a graph, so that it can be run by another graph with `ComputeMeshroomScene`, or set with `meshroom_batch --graphInput NAME=VALUE`.
Connect the attributes you want to expose to their **Input attributes** or **Output attributes** pin.
A graph has at most one of each.
