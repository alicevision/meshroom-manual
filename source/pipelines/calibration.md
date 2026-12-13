# Calibration

## Distortion Calibration

This pipeline computes the distortion of a lens from photos of a checkerboard.
Use it to calibrate a lens once, then reuse the result for camera tracking or photogrammetry.

**Capture:**

- Use a printed or displayed checkerboard, flat and without reflections.
- Fill the whole frame with the checkerboard, including the corners of the image.
- Use the same lens, zoom and focus as for your shot.

**Steps:**

| Node | What it does |
|---|---|
| {doc}`/node-reference/CameraInit` | Reads the photos. |
| {doc}`/node-reference/CheckerboardDetection` | Finds the checkerboard corners in each photo. |
| {doc}`/node-reference/DistortionCalibration` | Computes the distortion model of the lens. |
| {doc}`/node-reference/ExportDistortion` | Writes the distortion as a Nuke node and as STMaps, and an undistorted image to check the result. |

Use the **Lens Distortion Viewer** of the {doc}`Image Viewer </user-guide/2dviewer>` to see the distortion.

## Color Calibration

This pipeline corrects the colors of your images with a color checker chart (Macbeth chart).

**Capture:** take a photo of the color checker in the same light as your images.

**Steps:**

| Node | What it does |
|---|---|
| {doc}`/node-reference/CameraInit` | Reads the images. |
| {doc}`/node-reference/ColorCheckerDetection` | Finds the color checker in the images. |
| {doc}`/node-reference/ColorCheckerCorrection` | Computes the color correction from the chart and applies it to the images. |

Use **Display Color Checker** in the Image Viewer to check the detection.

:::{note}
These nodes are in beta.
`ColorCheckerDetection` needs a detection model.
If the node is missing or fails, check that your Meshroom build includes it.
:::
