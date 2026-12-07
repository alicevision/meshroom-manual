# GUI User Guide

This guide explains the Meshroom interface.
If you are new to Meshroom, start with the {doc}`/getting-started/first-reconstruction` tutorial.

## Home page

When you start Meshroom, the home page opens.
From there, you create a new project from a pipeline, or open a recent project.
See {doc}`home-page`.

## Main window

When a project is open, the main window shows the project in several panels.

```{image} /images/user-guide/workspace.png
:alt: Main window of Meshroom with numbered parts
```

1. **Home button and menus**: go back to the home page, and open the File, Edit, View, Process and Help menus.
   See {doc}`panels`.
2. **Compute button**: compute all the nodes of the project.
   The bar under the menus shows the global progress.
   See {doc}`start`.
3. **Plugin Manager**: install and update plugins.
   See {doc}`plugins`.
4. **Image Gallery**: the input images of the project.
   See {doc}`import-images`.
5. **Image Viewer**: look at an image, or at the images computed by a node.
   See {doc}`2dviewer`.
6. **3D Viewer**: look at the 3D results, such as cameras, point clouds and meshes.
   See {doc}`3dviewer`.
7. **Graph Editor**: the nodes of the project and their connections.
   The other tabs of this area are the **Task Manager**, the **Script Editor** and the **Curve Editor**.
   See {doc}`graph-editor` and {doc}`other-panels`.
8. **Node Editor**: the settings, logs and files of the selected node.
   See {doc}`node-editor`.
9. **Status bar**: the cache folder of the project, and the latest messages.

You can move, resize, close and float every panel.
See {doc}`panels`.
For all the keyboard shortcuts, see {doc}`shortcuts`.

```{toctree}
:maxdepth: 2

home-page
panels
import-images
graph-editor
node-editor
start
2dviewer
3dviewer
other-panels
plugins
shortcuts
nodes
writing-nodes
environment-variables
supported-formats
import-old
```
