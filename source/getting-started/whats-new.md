# What's new in Meshroom 2026

This page lists the main changes since Meshroom 2025.
For the full list with a link to each change, see the {doc}`/references/changelog`, and the release notes of [Meshroom](https://github.com/alicevision/Meshroom/releases) and [AliceVision](https://github.com/alicevision/AliceVision/releases).

## Interface

- A new {doc}`home page </user-guide/home-page>`: pipelines grouped by category, recent projects with their state, the Plugin Manager and a card when a new version is available.
- {doc}`Panels </user-guide/panels>` you can move, split and float, and saved workspaces.
- A new {doc}`3D Viewer </user-guide/3dviewer>`, with an inspector, PBR shading and USD files.
- New panels: the {doc}`Curve Editor and the Text Viewer </user-guide/other-panels>`.
- In the {doc}`Image Viewer </user-guide/2dviewer>`: histogram, waveform and vector scope, and a timeline in the Sequence Player.
- In the {doc}`Graph Editor </user-guide/graph-editor>`: backdrops, node search with `Tab`, buttons above the selected node, and renaming nodes.
- In the {doc}`Node Editor </user-guide/node-editor>`: a Files tab, groups you can fold, and tables.
- Nodes and pipelines grouped in sub-menus, with new categories.
- **File > Save New Version** and templates saved as `.mgt` files.

## Plugins

- The {doc}`Plugin Manager </user-guide/plugins>` and the `meshroom_plugins` command install plugins from meshroomHub.
- Plugins can bring their own Python environment, data files and settings.
- Plugins can add their own {doc}`menus </developer-guide/menus>`.
- New node types for developers: input, output and inline nodes. See {doc}`/developer-guide/index`.

## Pipelines

- A new default {doc}`photogrammetry </pipelines/photogrammetry>` pipeline, with a modular SfM (`SfMBootStrapping` and `SfMExpanding`).
  The old one is the **Photogrammetry Legacy** pipeline.
- New {doc}`camera tracking </pipelines/camera-tracking>` pipelines: with depth priors, with RoMa matching, with LiDAR data, and nodal tracking.
- {doc}`Object reconstruction </pipelines/object>` with automatic masks from a text prompt.
- {doc}`LiDAR </pipelines/lidar>` meshing from E57 files.
- USD everywhere: scenes are saved as `.usda` files, and meshes can be exported to USD and glTF.

## Command line and render farms

- New tools: {doc}`meshroom_info </command-line/info>`, {doc}`meshroom_plugins </command-line/plugins>` and {doc}`meshroom_localfarm </command-line/localfarm>`.
- `meshroom_batch` can set the inputs of each input node, the outputs of each output node, and graph inputs.
- The render farm submitters moved to plugins.
  Meshroom includes a {doc}`local farm </rendering-farms/submitters>`.

## Removed

- Live Reconstruction and Augment Reconstruction were removed.
- Some old nodes were removed or renamed.
  See {doc}`/user-guide/import-old` to open older projects.
