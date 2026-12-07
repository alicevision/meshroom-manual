# LiDAR

:::{note}
LiDAR support is new and still experimental.
:::

## Lidar Meshing

This pipeline builds a mesh from LiDAR scans.

| Node | What it does |
|---|---|
| {doc}`/node-reference/ImportE57` | Reads one or more E57 files, the standard format of LiDAR scanners. |
| {doc}`/node-reference/LidarMeshing` | Builds a mesh from each part of the point cloud. |
| {doc}`/node-reference/LidarMerging` | Merges the parts into one mesh. |
| {doc}`/node-reference/LidarDecimating` | Reduces the number of triangles of the mesh. |
| {doc}`/node-reference/CopyFiles` | Copies the mesh to an output folder. |

Set the E57 files in the input of `ImportE57`.
Large scans are split into parts, computed in parallel.

## LiDAR and camera tracking

Two camera tracking pipelines use LiDAR data to track a shot in the space of the scan:

- **Camera Tracking Lidar With Mesh Resection**: you place survey points on some frames to align them on the LiDAR mesh (`MeshResection`), then the whole shot is tracked.
- **Camera Tracking Lidar Experimental**: uses camera poses and survey points from other tools, such as 3DEqualizer, as constraints.

See {doc}`camera-tracking`.
