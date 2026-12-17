# Home page

The home page opens when you start Meshroom.
From there, you start a new project from a pipeline, or you go back to a recent project.

To come back to the home page from a project, click the **Home** button at the top left of the main window.

```{image} /images/user-guide/home.png
:alt: Home page of Meshroom with numbered parts
```

1. **Links** to this manual, the release notes and the Meshroom website.
2. **Plugin Manager**: install and update {doc}`plugins <plugins>`.
3. **News**: this card appears when a newer version of Meshroom is available.
   Click it to open the release page.
4. **New Project**: the pipelines you can start from, grouped by category.
5. **Empty project**: a project with no node, to build your own graph.
6. **Filters**: show only the projects in a given state.
7. **Projects**: the projects you opened recently, most recent first.
8. **Open**: open a project file (`.mg`) that is not in the list.
9. **Project card**: click it to open the project.

## Start a new project

```{image} /images/getting-started/home-new-project.png
:alt: New Project section, with the pipelines grouped by category
```

Click a pipeline in the **New Project** section.
Meshroom opens a new, unsaved project with the nodes of this pipeline.
Then import your images, save the project and compute it.

- Each **category** has its own color, also used for the icon of its pipelines and on the project cards.
- Hover a pipeline to read its description.
- When a category has many pipelines, click **Show remaining** to see all of them, and **Show less** to go back.
- Click the arrow next to **New Project** to fold the section and see more projects.
- The number next to **New Project** is the number of available pipelines.

The pipelines come from plugins.
Meshroom includes the pipelines of AliceVision, see {doc}`/pipelines/index`.
Other plugins can add more pipelines, see {doc}`plugins`.
You can also save your own pipelines as templates, see [Templates](/pipelines/index.md#templates).

:::{tip}
You can also start a project from the **File > New Pipeline** menu, or from the command line:
`Meshroom --pipeline photogrammetry --import /path/to/images`.
:::

## Recent projects

The **Projects** section shows the projects you opened or saved recently, up to 40.

```{image} /images/user-guide/home-projects.png
:alt: Recent projects in different states
```

### Project cards

Each card shows:

- a **thumbnail**: the first input image of the project.
  It is grayed out when the project is not fully computed.
- the **state** of the project, on the thumbnail.
  For a running project, a bar under the thumbnail shows the progress.
- the **name** of the project file.
- the **pipeline** the project was created from, with the color of its category, and the **date** of the last change.

::::{grid} 2

:::{grid-item}
```{image} /images/user-guide/home-card-hover.png
:alt: Project card when the mouse is over it
```
:::

:::{grid-item}
Hover a card to see more details:

- the number of input images
- the number of computed nodes, out of the total number of nodes

After a moment, a tooltip shows the full path of the project file.
:::

::::

### Project states

| State | Meaning |
|---|---|
| Not computed | No node has been computed yet. |
| Partially computed | Some nodes are computed, others are not. |
| Computed | All the nodes are computed. |
| Scheduled | Nodes are waiting to be computed. **Scheduled · Farm** means they wait on a render farm. |
| Running | Nodes are being computed on this computer. The progress is shown in percent. |
| On farm | Nodes are being computed on a render farm. The progress is shown in percent. |
| Failed | A node failed. Open the project and look at the red node. |
| File missing | The project file was moved or deleted. |
| Unreadable file | The project file cannot be read, for example because it is damaged. |

Meshroom reads the state of the projects again each time you come back to the home page.

### Filters

Use the filter buttons next to **Projects** to show only some projects.
The number on each button is the number of projects in this state.

| Filter | Shows |
|---|---|
| All projects | All the recent projects. |
| Running or scheduled | The projects being computed, or waiting to be computed. |
| Computed | The fully computed projects. |
| Not computed or partial | The projects that still have nodes to compute. |
| Failed | The projects with a failed node. |

For example, the **Failed** filter shows the projects you need to look at:

```{image} /images/user-guide/home-filter-failed.png
:alt: Recent projects filtered on the failed ones
```

### Card menu

Right-click a card to:

- **Open** the project
- **Copy Path** of the project file
- **Remove from List**: the project file is not deleted

:::{tip}
To open the last project directly when starting Meshroom, use `Meshroom -1`.
Use `-2` and `-3` for the projects before it.
:::
