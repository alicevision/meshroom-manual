# Node Editor

The Node Editor shows the details of the node selected in the {doc}`graph-editor`.

```{image} /images/user-guide/node-editor-header.png
:alt: Header of the Node Editor
```

The header shows:

- the **name** of the node.
  Double-click it to rename the node, then press `Enter`.
- the **computation time** of the node.
- a **search** button to find a setting by name.
- a **menu** to filter the settings and to open the cache folder of the node.

The header is orange for a node in beta version:

```{image} /images/user-guide/node-editor-beta.png
:alt: Orange header of a beta node
```

It is dark red for a node that comes from a user plugin, not maintained by the Meshroom team:

```{image} /images/user-guide/node-editor-user.png
:alt: Dark red header of a user node
```

The tabs at the bottom show the different views of the node.

::::{tab-set}

:::{tab-item} Attributes
```{image} /images/user-guide/node-editor-attributes.png
:alt: Attributes tab
```

The settings of the node, also called attributes.

- Inputs connected to another node show a link icon.
  Their value comes from the other node.
- The name is in **bold** when the value is not the default one.
- Hover a name to read what the setting does.
- Right-click a setting to reset it to its default value, copy or paste its value, or open a file.
- Some settings are grouped.
  Click the arrow of a group to fold or unfold it.
- Lists of groups can be shown as a table.
  Click **Open as Table** to edit them in a separate window.

Advanced settings are hidden by default.
Use the menu of the header and check **Advanced** to show them.
The same menu filters the settings: inputs, outputs, default values, modified values, connected or not connected.
:::

:::{tab-item} Log
```{image} /images/user-guide/node-editor-log.png
:alt: Log tab
```

The log of the node.
Read it when a node fails: the error is usually at the end.

Large nodes are split into **chunks**, computed one after the other or in parallel.
Select a chunk on the left to see its log.

The buttons let you reload the log, go to the top or the bottom, copy the log, and open it in an external editor.
:::

:::{tab-item} Statistics
```{image} /images/user-guide/node-editor-statistics.png
:alt: Statistics tab
```

The use of the CPU, RAM and GPU during the computation of each chunk.
Use it to check if your computer is the limit, for example if the RAM is full.
:::

:::{tab-item} Status
```{image} /images/user-guide/node-editor-status.png
:alt: Status tab
```

Technical information on the computation, such as its state and its command line.
Useful to report a problem.
:::

:::{tab-item} Files
```{image} /images/user-guide/node-editor-files.png
:alt: Files tab
```

The files written by the node in its cache folder.
Double-click a folder to open it, or a file to open it with its default program.
Click the folder icon to open the folder in your file manager.
:::

:::{tab-item} Documentation
```{image} /images/user-guide/node-editor-documentation.png
:alt: Documentation tab
```

What the node does, its version and the plugin it comes from.
The same text is in the {doc}`/node-reference/index`.
:::

:::{tab-item} Notes
```{image} /images/user-guide/node-editor-notes.png
:alt: Notes tab
```

Information you add to the node:

- **Comments**: a note about this node.
  A comment icon appears on the node in the graph.
- **Node's Label**: a name to show instead of the default one.
- **Color**: a color for the node.
- **Invalidation Message**: a text that changes the cache folder of the node.
  Use it to compute the node again in a new folder, without changing its settings.
:::

::::
