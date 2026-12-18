# Computing

## Compute the project

Click the **Compute** button at the top of the window, or use **Process > Compute All Nodes**.
Meshroom saves the project, then computes all the nodes in order.

To compute only one node and the nodes it needs, select the node and click the **Compute** button above it, or right-click it and select **Compute**.

While nodes are computing, the graph is locked: you cannot change the nodes that are computing or waiting.

To stop, click the **Compute** button again (its icon changes while computing), or use **Process > Stop Computation**.
The nodes already computed keep their results.

## Node states

The colored bar of each node shows its state.

| Color | State |
|---|---|
| No color | Not computed |
| Cyan | Waiting to be computed |
| Orange | Running |
| Green | Done |
| Red | Error |
| Pink | Stopped |

The bar at the top of the window shows the global progress of the project.

When a node fails:

1. Select it and open the **Log** tab of the {doc}`Node Editor <node-editor>`.
   The error is usually at the end of the log.
2. Fix the problem, for example change a setting.
3. Compute again.
   Meshroom only computes the nodes that are not done yet.

## Results and cache folder

Each node writes its results in the cache folder of the project.
By default, it is a `MeshroomCache` folder next to the project file.
The status bar shows its path.

Inside, each node has its own folder: `MeshroomCache/<NodeType>/<unique id>/`.
To open the folder of a node, right-click the node and select **Open Folder**, or use the **Files** tab of the Node Editor.

The unique id depends on the settings of the node and of the nodes before it.
When you change a setting, the id changes, and the node must be computed again.
The old results are kept: if you set the setting back, Meshroom finds them again.
See {doc}`nodes` for more details.

To save disk space, right-click a node and select **Delete Data**.

:::{tip}
To copy the final results out of the cache folder, add a `CopyFiles` node after the last node and set its **Output Folder**.
When you start a pipeline from the command line with `-o /path/to/output`, the pipeline already has this node.
:::

## Compute on a render farm

You can send the nodes to a render farm instead of computing them on your computer.
This is useful for large projects, or when your computer has no GPU.

- Click the **Submit** button at the top of the window, or use **Process > Submit All Nodes**.
- Use **Process > Submitter Selection** to choose the farm.

The **Submit** button only appears when a submitter is installed.
Meshroom includes a submitter for a local farm on Linux.
See {doc}`/rendering-farms/submitters`.

## Fix locked nodes

If Meshroom crashes or is closed during a computation, some nodes may stay in the waiting or running state.
To fix them, select the nodes and open the menu at the top right of the Graph Editor:

- **Clear Pending Status** resets the nodes that wait for a computation that will never start.
- **Unlock Selected Node** unlocks the nodes so you can change them.
  You can also right-click a node and select **Unlock Node**.
