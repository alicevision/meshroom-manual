# Pipelines

A pipeline is a ready-made graph of nodes for one task, such as building a 3D model or tracking a camera.
In Meshroom, pipelines are saved as **templates** (`.mgt` files).

Pick a pipeline on the {doc}`home page </user-guide/home-page>`, or with **File > New Pipeline**.
Meshroom creates a new project with the nodes of the pipeline.
You can then change the settings, and add or remove nodes.

## List of pipelines

Meshroom includes the pipelines of the AliceVision plugin.
Some of them use nodes from other plugins: install these plugins first, see {doc}`/user-guide/plugins`.
Without them, the missing nodes are shown as unknown nodes and cannot be computed.

:::{dropdown} 3D Reconstruction
:open:

| Pipeline | What it does | Needs |
|---|---|---|
| {doc}`Photogrammetry <photogrammetry>` | Builds a textured mesh from photos. The default pipeline. | NVIDIA GPU |
| {doc}`Photogrammetry Draft <photogrammetry>` | Same, without depth maps. Faster, less detailed. | |
| {doc}`Photogrammetry Legacy <photogrammetry>` | The photogrammetry pipeline of Meshroom 2025 and older. | NVIDIA GPU |
| {doc}`Photogrammetry Object <object>` | Builds only the object of interest, found from a text prompt. | NVIDIA GPU, mrSegmentation |
| {doc}`Photogrammetry Object Turntable <object>` | Same, for an object on a turntable in front of a fixed camera. | NVIDIA GPU, mrSegmentation |
| {doc}`Photogrammetry Object Two Sides <object>` | Builds the two sides of an object, then merges them. | NVIDIA GPU, mrSegmentation |
| {doc}`Lidar Meshing <lidar>` | Builds a mesh from LiDAR scans (E57 files). | |
:::

:::{dropdown} Camera Tracking

| Pipeline | What it does | Needs |
|---|---|---|
| {doc}`Camera Tracking <camera-tracking>` | Finds the camera motion of a video shot, with a lens grid. | NVIDIA GPU, mrSegmentation, mrBlenderSfmRenderer |
| {doc}`Camera Tracking Without Calibration <camera-tracking>` | Same, without a lens grid. | NVIDIA GPU, mrSegmentation, mrBlenderSfmRenderer |
| {doc}`Photogrammetry And Camera Tracking <camera-tracking>` | Uses extra photos of the set to help the tracking. | NVIDIA GPU, mrSegmentation, mrBlenderSfmRenderer |
| {doc}`Nodal Camera Tracking <camera-tracking>` | For a camera that only rotates, on a tripod head. With or without a lens grid. | mrSegmentation, mrBlenderSfmRenderer |
| {doc}`Camera Tracking Depth <camera-tracking>` | Uses depth estimated by machine learning to help the tracking. | NVIDIA GPU, mrSegmentation, mrBlenderSfmRenderer, mrIntrinsicImageDecomposition |
| {doc}`Camera Tracking Roma <camera-tracking>` | Uses dense machine learning matching, for difficult shots. | mrSegmentation, mrBlenderSfmRenderer, mrRomatch |
| {doc}`Camera Tracking Lidar With Mesh Resection <camera-tracking>` | Aligns the shot on a LiDAR mesh of the set. | mrSegmentation, mrBlenderSfmRenderer |
| {doc}`Camera Tracking Lidar Experimental <camera-tracking>` | Uses LiDAR and survey data. Experimental. | mrSegmentation, mrBlenderSfmRenderer |
| Legacy versions | The camera tracking pipelines of Meshroom 2025 and older. | |
:::

:::{dropdown} HDR & Panorama

| Pipeline | What it does | Needs |
|---|---|---|
| {doc}`HDR Fusion <hdr>` | Merges brackets of photos into HDR images. | |
| {doc}`Panorama HDR <hdr>` | Builds an HDR panorama from brackets. | |
| {doc}`Panorama Fisheye HDR <hdr>` | Same, with a fisheye lens. | |
:::

:::{dropdown} Calibration

| Pipeline | What it does | Needs |
|---|---|---|
| {doc}`Distortion Calibration <calibration>` | Computes the lens distortion from photos of a checkerboard. | |
| {doc}`Color Calibration <calibration>` | Corrects the colors with a color checker chart. | |
:::

:::{dropdown} Photometric Stereo

| Pipeline | What it does | Needs |
|---|---|---|
| {doc}`Photometric Stereo <photometric-stereo>` | Computes normal and albedo maps from photos taken with different lights. | |
| {doc}`Multi View Photometric Stereo <photometric-stereo>` | Uses photometric stereo to add fine details to a photogrammetry mesh. | NVIDIA GPU |
:::

:::{dropdown} Image Processing

| Pipeline | What it does | Needs |
|---|---|---|
| Raw Image Conversion | Converts images, for example RAW photos to EXR, with the `ImageProcessing` node. | |
:::

```{toctree}
:hidden:

photogrammetry
object
camera-tracking
hdr
calibration
photometric-stereo
lidar
```

## Templates

A template is a pipeline saved as a file, with the `.mgt` extension.
Templates have no input images and no results: they only hold nodes, settings and connections.

### Save your own template

1. Build a project with the nodes and settings you want to reuse.
2. Use **File > Templates > Save As Template...** (`Ctrl+Shift+T`).
3. Give the template a name, a category, an icon and a description.
   They are shown on the home page.

To change a template, open it with **File > Templates > Open Template**.
Striped lines in the background of the Graph Editor show that you are editing a template.
Click the template badge in the Graph Editor to change its name, category, icon or description.

To make your templates appear on the home page, put them in a plugin, or add their folder to the `MESHROOM_PIPELINE_TEMPLATES_PATH` environment variable.
See {doc}`/user-guide/plugins`.

:::{note}
Meshroom 2025 and older saved templates as `.mg` files.
Meshroom still reads them.
Save them again as `.mgt` to use the new template information.
:::

### Pipelines on the command line

List the available pipelines:

```bash
meshroom_info pipelines             # all the pipelines
meshroom_info pipelines -n photogrammetry
```

Run a pipeline without the interface:

```bash
meshroom_batch -p photogrammetry -i /path/to/images -o /path/to/output
```

See {doc}`/command-line/index`.
