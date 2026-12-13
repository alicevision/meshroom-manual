# `meshroom_info`

Show information on Meshroom, its nodes and its pipelines.

```bash
meshroom_info version                  # version of Meshroom
meshroom_info version -p               # with the installation path
meshroom_info pipelines                # all the pipelines
meshroom_info pipelines -n photogrammetry
meshroom_info nodeinfo                 # all the nodes
meshroom_info nodeinfo -n Texturing --default_value
```

| Command | What it shows |
|---|---|
| `version` | The version of Meshroom. `-p` also shows where it is installed. |
| `pipelines` | The available pipelines. `-n NAME` shows the details of one pipeline. |
| `nodeinfo` | The available nodes. `-n NAME` shows the settings of one node, and `--default_value` their default values. |

Use it to find the names of pipelines and settings for {doc}`batch`.
