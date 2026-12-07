# How nodes work

A Meshroom project is a graph of nodes.
Each node is one task, for example finding feature points or building a mesh.

## Attributes

The settings of a node are called **attributes**.

- **Inputs** are the settings and the data the node reads.
- **Outputs** are the results the node writes, usually files in its cache folder.

You change the inputs in the {doc}`Node Editor <node-editor>`.
Some inputs are **advanced**: they are hidden by default and are useful for experts or for testing.

## Edges

An edge connects an output of a node to an input of another node.
The second node then uses the result of the first one, so it waits until the first one is computed.

A node runs only when all the nodes it needs are computed.
This makes it easy to build complex graphs: Meshroom finds the order by itself.

You can also connect two inputs, to share the same value between several nodes.

## Node types

| Type | What it does | Examples |
|---|---|---|
| Compute node | Runs a computation and writes results in the cache folder. | `FeatureExtraction`, `Meshing` |
| Input node | Holds the inputs of a pipeline, such as images or files. It does not compute anything. | `CameraInit`, `InputFile` |
| Output node | Copies the results of a pipeline to a folder of your choice. | `CopyFiles` |
| Inline node | Computes a small value, such as a file name, from other values. It has no cache folder and no log. | `PathJoin`, `StringJoin` |
| Backdrop | A frame to organize the graph. It does not compute anything. | `Backdrop` |

## Cache folder and unique id

Each node writes its results in its own folder: `MeshroomCache/<NodeType>/<unique id>/`.

The unique id is computed from the values of the inputs of the node.
It also depends on the inputs of the nodes before it.

- When you change an input, the id changes: the node and all the nodes after it must be computed again.
- The old results are not deleted.
  If you set the input back to its old value, the id is the same as before, and Meshroom finds the old results.
- Two identical nodes, with the same inputs, share the same folder.
  They are only computed once.

Some inputs do not change the result, for example the level of the log messages.
They do not change the id.

To compute a node again without changing its settings, set an **Invalidation Message** in its **Notes** tab.

## Chunks

Some nodes are split into **chunks**: each chunk processes a part of the data, for example a group of images.
Locally, chunks are computed one after the other.
On a {doc}`render farm </rendering-farms/submitters>`, they can be computed at the same time on different computers.

The Log, Statistics and Status tabs of the Node Editor show the information of each chunk.

## Files of a node

In the folder of each node, Meshroom writes:

- the **results** of the node
- the **log** of each chunk (`<chunk>.log`)
- the **status** of each chunk (`<chunk>.status`): state, start and end time, computer
- the **statistics** of each chunk (`<chunk>.statistics`): use of CPU, RAM and GPU

## Versions and upgrades

Each node has a version.
When a new version of Meshroom changes a node, projects saved with the old version show it as a compatibility node.
See {doc}`import-old`.

To write your own nodes, see {doc}`/developer-guide/writing-nodes`.
