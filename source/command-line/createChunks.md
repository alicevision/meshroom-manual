# `meshroom_createChunks`

:::{note}
This tool is used by the render farm submitters, such as the local farm.
You do not need to run it yourself.
It may not be included in every Meshroom build.
:::

On a render farm, it computes a node of a project: it creates the chunks of the node, then computes them.

| Option | What it does |
|---|---|
| `GRAPHFILE.mg` | The project. |
| `--submitter` | Name of the submitter that created the job. |
| `--node NODE` | The node to compute. |
| `--forceStatus`, `--forceCompute`, `--extern`, `--cache`, `--inCurrentEnv` | Same as {doc}`compute`. |
