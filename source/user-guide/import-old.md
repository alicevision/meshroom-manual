# Upgrading projects

You can open projects saved with an older version of Meshroom.
Some of their nodes may have changed since.

## Compatibility nodes

When a node of the project does not match the current version, Meshroom shows it as a **compatibility node**, with a badge, and opens this message: "Compatibility issues detected".

| Issue | Meaning | What to do |
|---|---|---|
| Version or description conflict | The node changed in the new version. | Upgrade it. |
| Unknown node type | The node does not exist anymore, or comes from a plugin that is not installed. | Install the plugin, or replace the node. |
| Plugin issue | The plugin of the node failed to load. | Check the plugin, see {doc}`plugins`. |

- Click **Upgrade** in the message to upgrade all the nodes that can be upgraded.
- Or click **Upgrade** on the badge of one node in the Graph Editor.

Upgrading can change the {doc}`unique id <nodes>` of the nodes, so they must be computed again.
You can undo the upgrade with `Ctrl+Z`.

A compatibility node cannot be computed until it is upgraded or replaced.

## Changes in Meshroom 2026

- The `Publish` node is now called `CopyFiles`.
  Old projects are converted automatically.
- Templates are saved as `.mgt` files.
  Old `.mg` templates still work.
- The default photogrammetry and camera tracking pipelines changed.
  The old ones are available as the **Legacy** pipelines.
- Some nodes were removed: `CameraCalibration`, `CameraLocalization`, `CameraRigCalibration`, `CameraRigLocalization`, `ImportKnownPoses`, `ImageSegmentation`.
  `ExportMaya` moved to a separate plugin.
- The render farm submitters moved to plugins.

## Opening a project in an older version

A project saved with a newer version of Meshroom may not open in an older version.
Keep a copy of your project before you open it in a new version.
