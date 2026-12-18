# Panels and menus

## Arrange the panels

Each panel has a tab with its name.
Several panels can share the same area: click a tab to show its panel.

- **Move a panel**: drag its tab onto another area.
  While you drag, Meshroom shows where the panel will go.
  Drop it in the center of an area to add it as a new tab, or on a side to split the area.
- **Resize**: drag the border between two areas.
- **Close a panel**: click the cross on its tab.
  To open it again, check it in the **View** menu.
- **Float a panel**: right-click its tab and select **Float**.
  The panel opens in its own window.
  To put it back, right-click its tab and select **Dock in Main Window**.

## Workspaces

A workspace is a saved layout of the panels.
Use the **View > Workspaces** menu:

- **Save Workspace As...** saves the current layout with a name.
- Click a saved workspace to restore its layout.
- The first entry restores the default layout.
- **Delete Workspace** removes a saved workspace.

Meshroom remembers the last layout when you close it.

## Menus

Plugins can add their own menus between **Process** and **Help**.
To write one, see {doc}`/developer-guide/menus`.

::::{tab-set}

:::{tab-item} File
```{image} /images/user-guide/menu-file.png
:alt: File menu
```

| Entry | Action |
|---|---|
| New | Create an empty project. |
| New Pipeline | Create a new project from a pipeline. The pipelines are grouped by category. |
| Open, Open Recent | Open a project file. |
| Save, Save As... | Save the project. |
| Save New Version | Save the project under a new name with an increased number, for example `scene.mg` becomes `scene1.mg`, then `scene2.mg`. |
| Templates | Open a pipeline template to edit it, or save the current project as a template. See {doc}`/pipelines/index`. |
| Import Images | Add images to the project. |
| Remove All Images | Remove all the images of the current image group. |
| Advanced > Import Project | Add the nodes of another project to the current one. |
| Advanced > NodeActions Settings | Ask for confirmation before deleting node data. |
| Quit | Close Meshroom. |
:::

:::{tab-item} Edit
```{image} /images/user-guide/menu-edit.png
:alt: Edit menu
```

| Entry | Action |
|---|---|
| Undo, Redo | Undo or redo the last change of the graph. |
| Cut, Copy, Paste Node(s) | Cut, copy or paste the selected nodes. You can paste nodes into another project. |
:::

:::{tab-item} View
```{image} /images/user-guide/menu-view.png
:alt: View menu
```

| Entry | Action |
|---|---|
| Panel names | Show or hide each panel. |
| Workspaces | Save and restore panel layouts. See [Workspaces](#workspaces). |
| Fullscreen | Show Meshroom in full screen. |
:::

:::{tab-item} Process
```{image} /images/user-guide/menu-process.png
:alt: Process menu
```

| Entry | Action |
|---|---|
| Compute All Nodes | Compute all the nodes of the project on this computer. |
| Submit All Nodes | Send all the nodes to a render farm. |
| Stop Computation | Stop the local computation. |
| Submitter Selection | Choose the render farm submitter to use. |

See {doc}`start` and {doc}`/rendering-farms/submitters`.
:::

:::{tab-item} Help
```{image} /images/user-guide/menu-help.png
:alt: Help menu
```

| Entry | Action |
|---|---|
| Online Documentation | Open this manual. |
| About Meshroom | Show the version of Meshroom, with links to the website, the source code and the bug reports. |
:::

::::

## Status bar

The status bar at the bottom of the window shows:

- the cache folder of the project, where all the results are written.
  Click the folder icon to open it.
- the latest message, for example when a project is saved.
  Click the icon on the right to see the previous messages.
