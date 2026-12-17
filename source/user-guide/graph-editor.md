# Graph Editor

The Graph Editor shows the nodes of the project and how they are connected.
Each node is one step of the processing.
The edges between nodes show which result is used by which node.

```{image} /images/user-guide/graph-nodes.png
:alt: Three nodes of the photogrammetry pipeline in the Graph Editor
```

To learn how nodes work, see {doc}`nodes`.

## Move around

| Action | Mouse or key |
|---|---|
| Pan | Middle mouse button, or `Alt` + left mouse button |
| Zoom | Mouse wheel |
| Fit all the nodes, or the selected nodes, in the view | `F` |

## Nodes

### Read a node

- The **title** is the name of the node.
  Blue titles mark the input and output nodes of a pipeline, such as `CameraInit` and `CopyFiles`.
- The **colored bar** under the title shows the state of the node: see {doc}`start`.
- The **inputs** are on the left, the **outputs** on the right.
- An **eye icon** in the title means the node has a result you can display.
  Double-click the node to show its result in the Image Viewer or the 3D Viewer.
- A **comment icon** means the node has a comment.
  Hover it to read the comment.
- An orange title with a **flask icon** means the node is in beta version.
  A dark red title with a **badge icon** means the node comes from a user plugin, not maintained by the Meshroom team.

  ```{image} /images/user-guide/graph-beta-user.png
  :alt: A beta node with an orange title and a user node with a dark red title
  ```

- Hover the bottom of a node and click the arrow to show or hide its settings as pins.

### Select nodes

- Click a node to select it.
  The {doc}`Node Editor <node-editor>` shows its settings.
- `Ctrl` + click or `Shift` + click adds nodes to the selection.
- Drag a rectangle on an empty area to select several nodes.

When a node is selected, buttons appear above it:

```{image} /images/user-guide/node-actions.png
:alt: Compute and Delete Data buttons above a selected node
```

- **Compute** computes the node and the nodes it needs.
- **Delete Data** deletes the results of the node.
- **Submit** sends the node to a render farm, when a submitter is set up.

### Add nodes

Press `Tab` or right-click an empty area to open the node menu.
Nodes are grouped by category.
Type a few letters to search for a node by name.

::::{grid} 2

:::{grid-item}
```{image} /images/user-guide/node-create-menu.png
:alt: Node menu with categories
```
:::

:::{grid-item}
```{image} /images/user-guide/node-create-search.png
:alt: Node menu filtered with the word mesh
```
:::

::::

The **Pipelines** category adds all the nodes of a pipeline at once.
The pipelines are grouped by category, as on the home page.

You can also drag and drop images or a project file onto the Graph Editor.

### Node menu

Right-click a node to open its menu.

```{image} /images/user-guide/node-context-menu.png
:alt: Context menu of a node
```

| Entry | Action |
|---|---|
| Compute, Submit | Compute the node, or send it to a render farm. Other entries appear while it is computing: Stop, Cancel, Interrupt Job, Retry Error Tasks. |
| Unlock Node | Unlock a node that stays locked, for example after a crash. |
| Open Folder | Open the folder of the node results. |
| Cut, Copy, Paste Node(s) | Use the clipboard. |
| Disconnect Node(s) | Remove all the edges of the selected nodes. |
| Duplicate Node(s) | Copy the selected nodes with their settings. Click the arrow to also copy all the nodes that follow. |
| Remove Node(s) | Remove the selected nodes. Click the arrow to also remove all the nodes that follow. |
| Delete Data | Delete the results of the node. Click the arrow to also delete the results of the nodes that follow. |

## Edges

- To connect two nodes, drag from an output pin to an input pin.
- To remove an edge, right-click it and select **Remove Edge**.
- To remove several edges, hold `Ctrl` + `Alt` and drag a line across them.

A dashed edge connects a setting, not a result.
Meshroom prevents edges that would create a loop.

## Backdrops

A backdrop is a colored frame behind a group of nodes.
Use it to organize a large graph and to write notes.

- Select some nodes and click **Add Backdrop** in the toolbar.
  The backdrop is created around them.
- Moving a backdrop moves the nodes on it.
- Write the text of the backdrop in its **Notes** tab, in the Node Editor.

## Toolbar

The toolbar is at the bottom left of the Graph Editor.

```{image} /images/user-guide/graph-toolbar.png
:alt: Graph Editor toolbar
```

| Button | Action |
|---|---|
| Fit | Fit all the nodes in the view (`F`). |
| Auto-Layout | Arrange the nodes automatically. |
| Add Backdrop | Add a backdrop around the selected nodes. |
| Color | Change the color of the selected nodes (`C`). |
| Search | Find a node by name. Use the arrows to go to the next or previous match. |

The menu at the top right of the Graph Editor has more options:

- **Refresh Nodes Status** reads the state of the nodes from the disk again.
- **Clear Pending Status** and **Unlock Selected Node** fix nodes that stay locked, for example after a crash.
  See {doc}`start`.
- **Auto Layout Depth** and **Refresh Nodes Method** change how the graph is laid out and refreshed.

## Keyboard shortcuts

| Key | Action |
|---|---|
| `Tab` | Open the node menu |
| `F` | Fit the view |
| `Delete` | Remove the selected nodes |
| `Alt` + `Delete` | Remove the selected nodes and all the nodes that follow |
| `D` | Duplicate the selected nodes |
| `Alt` + `D` | Duplicate the selected nodes and all the nodes that follow |
| `X` | Disconnect the selected nodes |
| `C` | Change the color of the selected nodes |
| `Ctrl` + `C`, `Ctrl` + `X`, `Ctrl` + `V` | Copy, cut, paste |
| `Shift` + `V` | Align the selected nodes vertically |
| `Shift` + `H` | Align the selected nodes horizontally |
| `Ctrl` + `Z`, `Ctrl` + `Shift` + `Z` | Undo, redo |
