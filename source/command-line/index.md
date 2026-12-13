# Command Line

Meshroom comes with command line tools.
They are in the Meshroom folder, next to the `Meshroom` executable.
Use them to run pipelines on a server, in scripts, or on a render farm.

| Tool | What it does |
|---|---|
| {doc}`meshroom_batch <batch>` | Create a project from a pipeline and compute it. |
| {doc}`meshroom_compute <compute>` | Compute an existing project, or one of its nodes. |
| {doc}`meshroom_submit <submit>` | Send a project to a render farm. |
| {doc}`meshroom_status <status>` | Show the state of the nodes of a project. |
| {doc}`meshroom_statistics <statistics>` | Show the resources used by the nodes of a project. |
| {doc}`meshroom_info <info>` | Show the version of Meshroom, and the available nodes and pipelines. |
| {doc}`meshroom_plugins <plugins>` | Install, update and remove plugins. |
| {doc}`meshroom_localfarm <localfarm>` | Start and stop the local farm. |
| {doc}`meshroom_newNodeType <newNodeType>` | Create a node from a command line program. |
| {doc}`meshroom_createChunks <createChunks>` | Used by render farms to compute a node. |

Each tool has a `--help` option that lists all its options.

Most tools have a `-v` (`--verbose`) option to choose how many messages are shown: `fatal`, `error`, `warning`, `info`, `debug` or `trace`.

## The GUI

The `Meshroom` executable itself accepts options too:

| Option | What it does |
|---|---|
| `PROJECT` | Open a project file, or a folder of images. |
| `-i`, `--import` | Import images or folders of images. |
| `-I`, `--importRecursive` | Import the images of a folder and its sub-folders. |
| `-p`, `--pipeline` | Pipeline to use for a new project. |
| `-s`, `--save` | Save the new project to this file. |
| `-o`, `--output` | Output folder of the output nodes. |
| `-0`, `--new` | Open an empty project. |
| `-1`, `-2`, `-3` | Open the most recent project, or the ones before it. |
| `--submitLabel` | Name of the jobs sent to a render farm. |
| `--env-help` | List the environment variables of Meshroom. |

```{toctree}
:hidden:

batch
compute
submit
status
statistics
info
plugins
localfarm
newNodeType
createChunks
```
