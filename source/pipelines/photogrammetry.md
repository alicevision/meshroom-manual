# Photogrammetry

Photogrammetry builds a textured 3D mesh from photos of an object or a place, taken from many points of view.
See {doc}`/capturing/capturing` for how to take the photos, and {doc}`/getting-started/first-reconstruction` for a tutorial.

There are three photogrammetry pipelines:

| Pipeline | When to use it |
|---|---|
| **Photogrammetry** | The default choice. Needs an NVIDIA GPU. |
| **Photogrammetry Draft** | Without an NVIDIA GPU, or for a quick preview. The mesh is built from the sparse point cloud, so it is less detailed. |
| **Photogrammetry Legacy** | To get the same results as Meshroom 2025 and older. |

## Steps

The pipeline has two parts.

### 1. Sparse reconstruction

It finds the position of each camera and a sparse cloud of 3D points.

| Node | What it does |
|---|---|
| {doc}`/node-reference/CameraInit` | Reads the images and their metadata, and sets up the cameras. |
| {doc}`/node-reference/FeatureExtraction` | Finds feature points in each image. |
| {doc}`/node-reference/ImageMatching` | Finds which images show the same parts of the scene. |
| {doc}`/node-reference/FeatureMatching` | Matches the feature points between these images. |
| {doc}`/node-reference/TracksBuilding` | Groups the matches into tracks: each track is one 3D point seen in several images. |
| {doc}`/node-reference/RelativePoseEstimating` | Estimates the relative position of each pair of images. |
| {doc}`/node-reference/SfMBootStrapping` | Starts the reconstruction from the best pair of images. |
| {doc}`/node-reference/SfMExpanding` | Adds the other cameras one by one, and refines the whole scene. |
| {doc}`/node-reference/SfMTransform` | Moves the scene, for example to put it at the center. |
| {doc}`/node-reference/SfMColorizing` | Gives a color to each 3D point. |

Double-click `SfMExpanding` to see the cameras and the points in the {doc}`3D Viewer </user-guide/3dviewer>`.
Check that most cameras are reconstructed before you go on: see the counters at the bottom of the {doc}`Image Gallery </user-guide/import-images>`.

### 2. Dense reconstruction

It builds the mesh and its texture.

| Node | What it does |
|---|---|
| {doc}`/node-reference/IntrinsicsTransforming` and {doc}`/node-reference/ExportImages` | Remove the lens distortion from the images. |
| {doc}`/node-reference/DepthMap` | Computes the depth of each pixel of each image. Needs an NVIDIA GPU. |
| {doc}`/node-reference/DepthMapFilter` | Removes the depth values that do not agree between images. |
| {doc}`/node-reference/Meshing` | Builds a mesh from the depth maps. |
| {doc}`/node-reference/MeshFiltering` | Cleans the mesh. |
| {doc}`/node-reference/Texturing` | Computes the texture of the mesh from the images. |
| {doc}`/node-reference/CopyFiles` | Copies the final files to an output folder. |

## Differences of the other versions

- **Photogrammetry Draft** has no `DepthMap` and `DepthMapFilter`.
  `Meshing` builds the mesh directly from the sparse point cloud.
  It uses the {doc}`/node-reference/StructureFromMotion` node for the sparse reconstruction.
- **Photogrammetry Legacy** uses {doc}`/node-reference/StructureFromMotion` instead of the five nodes from `TracksBuilding` to `SfMExpanding`, and {doc}`/node-reference/PrepareDenseScene` to prepare the images.

## Improve the result

See {doc}`/faq/reconstruction-parameters/reconstruction-parameters` for the main settings to change.
To reconstruct only one object and ignore the background, see {doc}`object`.
