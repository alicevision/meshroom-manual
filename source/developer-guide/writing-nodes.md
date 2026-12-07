# Your first node

This page creates a plugin with one node, step by step.
The next pages describe each part in detail.

## 1. Create the plugin folder

```text
myPlugin/
└── meshroom/
    └── myNodes/
        ├── __init__.py      (empty)
        └── CountLines.py
```

A plugin is a folder with a `meshroom` sub-folder.
Each node is a Python class, in a file with the same name, inside a Python package (a folder with an `__init__.py` file).

## 2. Write the node

```python
# CountLines.py
__version__ = "1.0"

from meshroom.core import desc


class CountLines(desc.Node):
    """Count the lines of a text file.

    This text is shown in the Documentation tab of the Node Editor.
    """

    category = "Custom"

    inputs = [
        desc.File(
            name="input",
            label="Input File",
            description="Text file to read.",
            value="",
        ),
    ]
    outputs = [
        desc.File(
            name="output",
            label="Result",
            description="File with the number of lines.",
            value="{nodeCacheFolder}/count.txt",
        ),
        desc.IntParam(
            name="count",
            label="Line Count",
            description="Number of lines, set by the computation.",
            value=None,
        ),
    ]

    def process(self, node):
        with open(node.input.value) as f:
            count = len(f.readlines())
        with open(node.output.value, "w") as f:
            f.write(f"{count}\n")
        node.count.value = count
```

- `inputs` and `outputs` list the {doc}`attributes <attributes>` of the node.
- `{nodeCacheFolder}` is replaced by the cache folder of the node.
- `value=None` makes `count` a dynamic output: its value is set by `process`.
- `__version__` is the version of the node. Change it when you change its attributes, see {doc}`computation`.

## 3. Load the plugin

Add the plugin folder to the `MESHROOM_PLUGINS_PATH` environment variable, then start Meshroom:

```bash
export MESHROOM_PLUGINS_PATH=/path/to/myPlugin
./Meshroom
```

Press `Tab` in the Graph Editor: the node is in the **Custom** category.

## 4. Change the code

While Meshroom is open, edit the file, then press `Ctrl+Shift+R` (**Reload Plugins Source Code**).
Meshroom loads the new code without restarting.

## Next steps

- {doc}`create-plugin`: plugin folder, dependencies, environment and templates.
- {doc}`node-types`: the base classes for nodes.
- {doc}`attributes`: all the attribute types.
- {doc}`computation`: chunks, resources, callbacks and versions.
- The nodes of the [AliceVision plugin](https://github.com/alicevision/AliceVision/tree/develop/meshroom/aliceVision), of the [Meshroom built-in nodes](https://github.com/alicevision/Meshroom/tree/develop/meshroom/nodes/general) and of the [meshroomHub plugins](https://github.com/meshroomHub) are good examples.
