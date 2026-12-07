# Camera tracking

Camera tracking finds the motion of the camera in a video shot.
The result is used in visual effects, to add 3D elements to the shot.

Meshroom exports:

- the animated camera as an Alembic file (`.abc`), for Maya, Houdini, Blender or Nuke
- the lens distortion, as a Nuke node and STMaps
- the images without lens distortion
- a sparse point cloud and a mesh of the set, as references

The camera tracking pipelines need the **mrSegmentation** plugin, to mask moving people and objects, and the **mrBlenderSfmRenderer** plugin, to render a preview of the result.
See {doc}`/user-guide/plugins`.

## Choose a pipeline

| Pipeline | When to use it |
|---|---|
| **Camera Tracking** | You shot a lens grid (checkerboard) with the same lens. The best choice. |
| **Camera Tracking Without Calibration** | You have no lens grid. The distortion is estimated from the shot. |
| **Photogrammetry And Camera Tracking** | You also took photos of the set. They help to find the camera and give a better mesh of the set. |
| **Nodal Camera Tracking** | The camera only rotates, for example on a tripod head. Normal tracking needs the camera to move. With or without a lens grid. |
| **Camera Tracking Depth** | The shot has little camera motion or few details. Depth estimated by machine learning (MoGe) helps. Needs the mrIntrinsicImageDecomposition plugin. |
| **Camera Tracking Roma** | Difficult shots: blur, few details, large changes of view. Uses RoMa dense matching. Needs the mrRomatch plugin. |
| **Camera Tracking Lidar With Mesh Resection** | You have a LiDAR scan of the set. You align some frames on the LiDAR mesh by hand, then the whole shot is tracked in the LiDAR space. |
| **Camera Tracking Lidar Experimental** | Uses LiDAR data and survey points. Experimental. |

The **Legacy** versions are the pipelines of Meshroom 2025 and older.
They are kept to get the same results as before.

## Import the images

These pipelines have several image groups.
Use the arrows of the {doc}`Image Gallery </user-guide/import-images>` to go from one group to the other.

| Group | Content |
|---|---|
| Shot | The frames of the shot, or the video file. |
| Lens grid | Photos of a checkerboard filling the frame, shot with the same lens and the same focus. Only in the pipelines with calibration. |
| Photogrammetry | Photos of the set. Only in **Photogrammetry And Camera Tracking**. |

## Steps

1. **Lens calibration**: `CheckerboardDetection` and `DistortionCalibration` compute the lens distortion from the lens grid.
   `ApplyCalibration` gives it to the cameras of the shot.
2. **Masks**: `ImageSegmentationSam3` masks the moving people and objects, so they are not used to track the camera.
3. **Keyframes**: `KeyframeSelection` picks a set of frames with enough motion between them.
4. **Keyframe tracking**: the keyframes are reconstructed like in {doc}`photogrammetry`.
5. **All frames**: the other frames are added to the reconstruction (`SfMExpanding`), then a last pass refines the camera path.
6. **Export**: `ExportAlembic` writes the animated camera, `ExportImages` the undistorted frames, `ExportDistortion` the lens distortion.
7. **Preview**: `ScenePreview` renders the reconstruction seen through the tracked camera, so you can check the result.
8. **Mesh**: a mesh of the set is built from the keyframes, as a reference for the 3D artists.
   This part needs an NVIDIA GPU.

## Check the result

- Double-click `ScenePreview` to play the preview in the Image Viewer with the {doc}`Sequence Player </user-guide/2dviewer>`.
- Double-click the final `SfMExpanding` node to see the camera path in the 3D Viewer.
- Drop the final SfMData file on the {doc}`Curve Editor </user-guide/other-panels>` to look for jumps in the camera path.
