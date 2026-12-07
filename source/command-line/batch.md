# `meshroom_batch`

Create a project from a pipeline, set its inputs and compute it, without the interface.

```bash
meshroom_batch -p photogrammetry -i /path/to/images -o /path/to/output -s /path/to/project.mg
```

This command:

1. creates a project from the `photogrammetry` pipeline,
2. imports the images of the folder,
3. sets the output folder,
4. saves the project to `project.mg`, with its cache folder next to it,
5. computes all the nodes.

To compute an existing project, use {doc}`compute` instead.

## Main options

| Option | What it does |
|---|---|
| `-p`, `--pipeline` | Name of a pipeline (see `meshroom_info pipelines`), or a template or project file. |
| `-i`, `--input` | Images, folders or files to import. |
| `-I`, `--inputRecursive` | Folders to scan with their sub-folders. |
| `-o`, `--output` | Output folder for the output nodes, such as `CopyFiles`. |
| `-s`, `--save` | Save the project to this file. |
| `--compute no` | Create and save the project, but do not compute it. |
| `--submit` | Send the project to a render farm instead of computing it here. |
| `--submitter` | Name of the submitter to use. |
| `-v`, `--verbose` | Level of the messages. |

## Pipelines with several image groups

Some pipelines have several input nodes, for example the camera tracking pipelines (shot and lens grid).
By default, `-i` sets the same inputs on all of them.
To set each one, use the name of the node:

```bash
meshroom_batch -p cameraTracking -i CameraInit_1=/path/to/shot CameraInit_2=/path/to/lensgrid -o /path/to/output
```

## Change settings

Change settings by node type or by node name:

```bash
meshroom_batch -p photogrammetry -i /path/to/images -o /path/to/output \
  --paramOverrides FeatureExtraction:describerPreset=high Texturing_1.textureSide=4096
```

Or with a JSON file, given with `--overrides`:

```json
{
    "FeatureExtraction_1": { "describerPreset": "high" },
    "Texturing_1": { "textureSide": 4096 }
}
```

To find the names of the settings, use `meshroom_info nodeinfo -n <NodeType>`, or look at the {doc}`/node-reference/index`.

## Advanced options

| Option | What it does |
|---|---|
| `-gi`, `--graphInput NAME=VALUE` | Set an input exposed by a `GraphInput` node of the pipeline. |
| `-o NODE=FOLDER` | Set the output folder of one output node. `-o NODE.ATTRIBUTE=VALUE` sets a setting of an output node, `-o NODETYPE:ATTRIBUTE=VALUE` sets it on all the output nodes of this type. |
| `--overrideCacheDir` | Use another cache folder. |
| `--setInvalidationString` | Set an invalidation message on all the nodes, to compute everything again in new folders. |
| `--toNode` | Only compute these nodes and the nodes they need. |
| `--forceStatus` | Compute even if the nodes are marked as running or submitted. |
| `--forceCompute` | Compute even if the nodes are already computed. |
| `--submitLabel` | Name of the job on the render farm. |

:::{note}
The `--cache` option of Meshroom 2025 was removed.
Use `--overrideCacheDir`, or `--save` to put the cache next to the project file.
:::
