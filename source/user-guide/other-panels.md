# Other panels

These panels share the area of the Graph Editor by default.
Click their tab to show them.

## Task Manager

```{image} /images/user-guide/panel-taskmanager.png
:alt: Task Manager
```

The Task Manager lists the nodes being computed, in order, with their state, their chunks and their progress.
**Exec Mode** says if the node runs on this computer or on a render farm.

The buttons on the left act on:

- **TASK**, the selected node: **Stop Task**, **Restart Task**, **Skip Task**.
- **JOB**, the whole computation: **Pause Job**, **Resume Job**, **Interrupt Job**, **Restart All Error Tasks**.

Right-click a line and select **Open Folder** to open the folder of the node.

## Script Editor

```{image} /images/user-guide/panel-scripteditor.png
:alt: Script Editor
```

The Script Editor runs Python code inside Meshroom.
Use it to automate tasks on the open project, for example to change a setting on many nodes.

The project is available with:

```python
from meshroom.ui import uiInstance

graph = uiInstance.activeProject.graph
for node in graph.nodes:
    print(node.name)
```

The buttons at the top let you:

- **Execute Script**
- **Load Script** from a file, **Save Script** to a file
- go to the previous or next script of the history, and **Clear History**
- **Clear Output Window**

The output of the script is shown on the right.

## Curve Editor

```{image} /images/user-guide/panel-curveeditor.png
:alt: Curve Editor with the position and rotation of a camera
```

The Curve Editor shows values that change over time as curves, for example the position and rotation of a camera along a video.
Drop an SfMData file (`.sfm`, `.abc`, `.usda`) on it to show the camera path of a camera tracking.

The list on the left shows the value of each curve at the playhead.

A curve can have an envelope, a colored area that shows how much its values vary.
A color band at the top can show one more value along the frames.

```{image} /images/user-guide/curve-editor-envelopes.png
:alt: Two curves with their envelopes, and a color band at the top
```

| Action | Mouse or key |
|---|---|
| Zoom | Mouse wheel |
| Pan | Middle or right drag |
| Scale X and Y separately | `Ctrl` + middle or right drag |
| Select a curve | Left click |
| Move the playhead | `Alt` + left drag, or left drag on the top bar |
| Limit the fit to an interval | `Shift` + left drag on the top bar. Double-click the interval to clear it. |
| Fit all the visible curves | `Home` |
| Fit the current curve | `F` |
| Hide the current curve, hide the other curves, show all | `H`, `Shift` + `H`, `Alt` + `H` |
| Remove the current curve | `Delete` or `X` |

The Curve Editor needs the curve viewer plugin of QtAliceVision, included in the Meshroom archives.
