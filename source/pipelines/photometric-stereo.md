# Photometric stereo

Photometric stereo computes the fine details of a surface from photos taken from the same point of view, but with the light in different positions.
It gives a normal map (the direction of the surface at each pixel) and an albedo map (the color without lighting).

This is also called Reflectance Transformation Imaging (RTI).

:::{note}
The photometric stereo nodes are optional when AliceVision is built.
If they are missing in your Meshroom, your build does not include them.
:::

## Single view photometric stereo

**Capture:**

1. Fix the camera on a tripod.
2. Place one or more shiny spheres (for example a chrome ball) next to the object.
   They show where the light comes from.
3. Take one photo for each light position.
   Move a light around the object, or use a light dome.
4. Put the photos in a folder whose name starts with `ps_`, for example `ps_statue`.
   Meshroom uses this prefix to group the photos taken from the same point of view.

See these videos for capture tips: [Introduction to RTI](https://www.youtube.com/watch?v=W-T5Sqp5C0U) and [Dataset capture with Highlight RTI](https://www.youtube.com/watch?v=ZfSWWfMqIQM).

**Steps:**

| Node | What it does |
|---|---|
| {doc}`/node-reference/CameraInit` | Reads the photos. |
| {doc}`/node-reference/SphereDetection` | Finds the spheres in the photos. |
| {doc}`/node-reference/LightingCalibration` | Computes the direction of the light in each photo from the spheres. |
| {doc}`/node-reference/PhotometricStereo` | Computes the normal and albedo maps. |

If the spheres are not found automatically, turn off **Automatic Sphere Detection** in `SphereDetection` and draw the spheres in the {doc}`Image Viewer </user-guide/2dviewer>`.

**Check the result:** double-click `PhotometricStereo` and choose the albedo or normal maps in the Image Viewer.
Turn on **Display Phong Lighting** to light the result with a light you can move.

## Multi View Photometric Stereo

This pipeline combines photogrammetry and photometric stereo.
It builds a mesh with photogrammetry, and adds the fine details found with photometric stereo.

**Capture:** for each point of view, take:

- one photo with even, ambient light.
  Put `ambient` in its file name.
  These photos are used to find the cameras.
- one photo for each light position, as for photometric stereo.

All the photos must be in folders whose names start with `ps_`.

A rig with fixed lights helps, for example a [ScanRig](https://github.com/alicevision/ScanRig).

The `SfMFilter` node separates the ambient photos, used for the photogrammetry, from the other photos, used for photometric stereo.
This pipeline needs an NVIDIA GPU for the depth maps.

## More photometric stereo plugins

The meshroomHub plugins add more photometric stereo methods based on machine learning: mrSDMUniPS, mrUniMSPS, mrLINOUniPS, mrLedGetter and mrPhotometricStereo.
See {doc}`/user-guide/plugins`.
