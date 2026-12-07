# Home page

The home page opens when you start Meshroom.
To come back to it from a project, click the **Home** button at the top left of the main window.

```{image} /images/user-guide/home.png
:alt: Home page of Meshroom with numbered parts
```

1. **Links** to this manual, the release notes and the Meshroom website.
2. **New Project**: the list of pipelines, grouped by category.
3. **Empty project**: create a project with no node.
4. **Project filters**: show only the projects with a given status.
5. **Projects**: the projects you opened recently.
6. **Open**: open a project file (`.mg`) that is not in the list.
7. **Project card**: click it to open the project.

## Start a new project

Click a pipeline in the **New Project** list.
Meshroom opens a new project with the nodes of this pipeline.
Then import your images, save the project and compute it.

The pipelines come from plugins.
Meshroom includes the pipelines of AliceVision.
Other plugins can add more pipelines, see {doc}`plugins`.
For a description of each pipeline, see {doc}`/pipelines/index`.

If a category has many pipelines, click **Show remaining** to see all of them.
Click the arrow next to **New Project** to hide the list.

:::{tip}
You can also start a project from the **File > New Pipeline** menu, or from the command line:
`Meshroom --pipeline photogrammetry --import /path/to/images`.
:::

## Open a recent project

The **Projects** list shows the projects you opened recently, with a thumbnail, the pipeline they come from, and their date.

```{image} /images/user-guide/home-projects.png
:alt: Recent projects with their status filters
```

A label on each thumbnail shows the state of the project:

| Label | Meaning |
|---|---|
| Not computed | No node has been computed yet. |
| Partially computed | Some nodes are computed, others are not. |
| Computed | All the nodes are computed. |
| Scheduled | Nodes are waiting to be computed, locally or on a render farm. |
| Running | Nodes are being computed. The progress is shown in percent. |
| Failed | A node failed. Its name is shown on the card. |
| File missing | The project file does not exist anymore. |
| Unreadable file | The project file cannot be read. |

Use the filter buttons next to **Projects** to show only the running, computed, not computed or failed projects.
The number next to each button is the number of projects with this status.

Right-click a card to:

- **Open** the project
- **Copy Path** of the project file
- **Remove from List**: the project file is not deleted

:::{tip}
To open the last project directly when starting Meshroom, use `Meshroom -1`.
Use `-2` and `-3` for the projects before it.
:::
