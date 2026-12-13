# HDR and panorama

These pipelines merge brackets of photos into HDR images, and stitch them into a 360° panorama.

| Pipeline | What it does |
|---|---|
| **HDR Fusion** | Merges each bracket of photos into one HDR image. |
| **Panorama HDR** | Merges the brackets, then stitches them into an HDR panorama. |
| **Panorama Fisheye HDR** | Same, for photos taken with a fisheye lens. |

## Capture

- Shoot each direction with several exposures (a bracket), for example 3, 5 or 7 photos with 2 EV between them.
- Use the same number of exposures for every direction.
- For a panorama, turn the camera around the center of the lens (the nodal point), ideally with a panoramic head.
- A motorized panoramic head can write a file with the angle of each photo.
  Meshroom can use it to place the photos.

## Steps

| Node | What it does |
|---|---|
| {doc}`/node-reference/CameraInit` | Reads the images. |
| {doc}`/node-reference/PanoramaPrepareImages` | Rotates the images if needed. |
| {doc}`/node-reference/LdrToHdrSampling`, {doc}`/node-reference/LdrToHdrCalibration`, {doc}`/node-reference/LdrToHdrMerge` | Group the brackets, compute the response of the camera, and merge each bracket into an HDR image. |
| {doc}`/node-reference/FeatureExtraction`, {doc}`/node-reference/ImageMatching`, {doc}`/node-reference/FeatureMatching` | Find and match feature points between the images. |
| {doc}`/node-reference/PanoramaInit` | Reads the motorized head file, and finds the fisheye circle. |
| {doc}`/node-reference/PanoramaEstimation` | Computes the rotation of each image. |
| {doc}`/node-reference/SfMTransform` | Sets the orientation of the panorama. |
| {doc}`/node-reference/PanoramaWarping` | Projects each image on the sphere. |
| {doc}`/node-reference/PanoramaSeams`, {doc}`/node-reference/PanoramaCompositing`, {doc}`/node-reference/PanoramaMerging` | Find the best seams and blend the images together. |
| {doc}`/node-reference/PanoramaPostProcessing` | Fills the holes and writes the final panorama. |

## Fisheye lenses

`PanoramaInit` finds the circle of the fisheye image automatically.
To set it by hand, select `PanoramaInit` and turn on **Display Fisheye Circle** in the {doc}`Image Viewer </user-guide/2dviewer>`, then move and resize the circle.

## Check the result

- Use the **Panorama Viewer** button of the Image Viewer to see the images placed on the sphere.
- Use **Display Camera Response Function** to check the camera response computed by `LdrToHdrCalibration`.
