# Computation, chunks and callbacks

This page describes the class properties and methods that control how a node is computed and how it reacts to changes.

## Node properties

| Property | Meaning | Default |
|---|---|---|
| Docstring of the class | Documentation of the node, shown in the Documentation tab and in the {doc}`/node-reference/index`. | `""` |
| `category` | Category in the node menu. Use `/` for sub-menus, for example `"Custom/Images"`. | `"Other"` |
| `__version__` (in the file) | Version of the node. | |
| `cpu`, `gpu`, `ram` | Resources the node needs. | `NORMAL`, `NONE`, `NORMAL` |
| `size` | Number of items the node processes. | 1 |
| `parallelization` | How to split the items into chunks. | No split |

## Compute

### process and processChunk

Write one of them in a `Node`:

- `process(self, node)` computes the whole node.
- `processChunk(self, chunk)` computes one chunk.
  `chunk.node` is the node and `chunk.range` the part to compute.

A `CommandLineNode` does not need them: it runs its `commandLine`.

### preprocess and postprocess

`preprocess(self, node)` runs once before the chunks, and `postprocess(self, node)` once after all of them.
Use them to prepare a shared file, or to merge the results of the chunks.
On a render farm, they are separate tasks.

### stopProcess

`stopProcess(self, chunk)` is called when the user stops the computation.
`CommandLineNode` already stops its program.
Write it in a `Node` if your code needs to stop something, such as a sub-process.

## Chunks

To split a node into chunks, set `size` and `parallelization`:

```python
class ProcessImages(desc.Node):
    size = desc.DynamicNodeSize("input")                  # one item per image of the input
    parallelization = desc.Parallelization(blockSize=40)  # 40 images per chunk

    def processChunk(self, chunk):
        start = chunk.range.start
        end = chunk.range.end   # first item after the chunk
        for i in range(start, end):
            ...
        ...
```

| Size | Number of items |
|---|---|
| `desc.StaticNodeSize(n)` | Always `n`. |
| `desc.DynamicNodeSize("attr")` | The size of the attribute: the number of elements of a list, or the size of the node connected to it. |
| `desc.MultiDynamicNodeSize(["a", "b"])` | The sum of the sizes of several attributes. |
| A function | `size = lambda node: node.count.value` |

| Parallelization | Chunks |
|---|---|
| `desc.Parallelization(blockSize=n)` | One chunk every `n` items. |
| `desc.Parallelization(staticNbBlocks=n)` | Always `n` chunks. |

`chunk.range` gives `iteration` (chunk index), `start`, `end`, `last`, `blockSize`, `effectiveBlockSize`, `fullSize` and `nbBlocks`.

For a `CommandLineNode`, `commandLineRange` adds the range to the command line of each chunk:

```python
class MyTool(desc.CommandLineNode):
    commandLine = "mytool {allParams}"
    commandLineRange = "--rangeStart {rangeStart} --rangeSize {rangeBlockSize}"
    size = desc.DynamicNodeSize("input")
    parallelization = desc.Parallelization(blockSize=40)
```

The names you can use are `{rangeIteration}`, `{rangeStart}`, `{rangeEnd}` (first item after the chunk), `{rangeLast}` (last item of the chunk), `{rangeBlockSize}`, `{rangeEffectiveBlockSize}` (size of this chunk, smaller for the last one), `{rangeFullSize}` and `{rangeBlocksCount}`.

## Resources

`cpu`, `gpu` and `ram` tell render farms what kind of computer the node needs.
The levels are `desc.Level.NONE`, `NORMAL`, `INTENSIVE` and `EXTREME`.

```python
class DenseNode(desc.Node):
    gpu = desc.Level.INTENSIVE
    ram = desc.Level.INTENSIVE
    # The level can depend on the settings of the node
    cpu = lambda node: desc.Level.INTENSIVE if node.attribute("highQuality").value else desc.Level.NORMAL
```

To give different resources to the `preprocess`, `process` and `postprocess` steps on a render farm, override `getSubmissionSettings`:

```python
class SampleNode(desc.Node):
    cpu = desc.Level.INTENSIVE

    def getSubmissionSettings(self, node):
        settings = super().getSubmissionSettings(node)
        settings.preprocess.ram = desc.Level.EXTREME
        return settings
```

## Callbacks

Methods of the node class called by Meshroom when something changes in the interface:

| Method | Called when |
|---|---|
| `on<Name>Changed(self, node)` | The attribute `<name>` changes. For example `onInputChanged` for the attribute `input`. Only for top-level attributes. |
| `on<Name>Clicked(self, node)` | The user clicks the `PushButtonParam` named `<name>`. |
| `onNodeCreated(self, node)` | The node is created in the graph. |
| `update(cls, node)`, `postUpdate(cls, node)` | Before and after the node is updated, when its inputs change. |

```python
class MyNode(desc.Node):
    inputs = [
        desc.File(name="input", label="Input", description="", value=""),
        desc.StringParam(name="baseName", label="Base Name", description="", value=""),
    ]

    def onInputChanged(self, node):
        import os
        node.baseName.value = os.path.splitext(os.path.basename(node.input.value))[0]
```

Callbacks are not called while a project is loading.

## Versions and upgrades

Set the version of the node at the top of its file:

```python
__version__ = "2.1"
```

When you change the attributes of a node, increase its version.
Projects saved with an older version show the node as a {doc}`compatibility node </user-guide/import-old>`, that the user can upgrade.

To convert the old values during the upgrade, write `upgradeAttributeValues`:

```python
from meshroom.core import Version

class MyNode(desc.Node):
    def upgradeAttributeValues(self, attrValues, fromVersion):
        # "quality" was a string before version 2.0, it is now a number
        if fromVersion < Version(2, 0):
            attrValues["quality"] = {"low": 1, "high": 3}.get(attrValues["quality"], 2)
        return attrValues
```
