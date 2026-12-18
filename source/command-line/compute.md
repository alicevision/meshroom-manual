# `meshroom_compute`

Compute an existing project, or some of its nodes.

```bash
meshroom_compute /path/to/project.mg
meshroom_compute /path/to/project.mg --toNode Meshing_1
```

| Option | What it does |
|---|---|
| `GRAPHFILE.mg` | The project to compute. |
| `--toNode NODE` | Compute this node and the nodes it needs. |
| `--node NODE` | Compute only this node. The nodes it needs must already be computed. |
| `-i`, `--iteration` | Compute only one chunk of the node. |
| `--forceStatus` | Compute even if the node is marked as running or submitted. |
| `--forceCompute` | Compute even if the node is already computed. |
| `--cache FOLDER` | Use another cache folder. |
| `--extern` | Used by render farms: the node was submitted from Meshroom. |
| `--preprocess`, `--postprocess` | Used by render farms: run the step before or after the chunks of the node. |
| `--printProcessLogs` | Also print the logs of the chunks in the terminal while they are computed, for example to read them in the logs of a render farm. Only used with `--node`. |
| `--inCurrentEnv` | Run the node in the current environment, without the environment of its plugin. |
| `-v`, `--verbose` | Level of the messages. |
