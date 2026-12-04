:::{warning}
These notes come from the Meshroom 2023 manual and may be outdated.
:::

CameraInit loads image metadata, sensor information and generates viewpoints.sfm and cameraInit.sfm. You can mix multiple cameras and focal lengths.
The CameraInit will create groups of intrinsics based on the images metadata.
It is still good to have multiple images with the same camera and same focal lengths as it adds constraints on the internal cameras parameters. But you can combine multiple groups of images, it will not decrease the quality of the final model.

:::{Note}
In some cases, some image(s) have no serial number to identify the camera/lens device. This makes it impossible to correctly group the images by device if you have used multiple identical (same model) camera devices. The reconstruction will assume that only one device has been used, so if two images share the same focal length approximation they will share the same internal camera parameters. If you want to use multiple cameras, add a corresponding serialnumber to the EXIF data.
:::


Details

The UID is based on the metadata. If there is no metadata it falls back to images file paths.

:::{note}
Issue: structure from motion reconstruction appears distorted, and has
failed to aligned some groups of cameras when loading images without
focal length

Solution: Keep the " Focal Length" init value but set the "Initial Focal
Length" to -1 if you are not sure of the value.

<https://github.com/alicevision/meshroom/issues/434>

% Default Field Of View: is this horizontal, vertical, or diagonal FOV?
:::
