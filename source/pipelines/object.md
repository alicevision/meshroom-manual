# Object reconstruction

These pipelines reconstruct one object and ignore the background.
They find the object in each image from a text prompt, for example "statue", and compute a mask around it.
The depth maps are only computed inside the masks: the result is cleaner and the computation is faster.

They need the **mrSegmentation** plugin and an NVIDIA GPU.
See {doc}`/user-guide/plugins`.

| Pipeline | When to use it |
|---|---|
| **Photogrammetry Object** | You move around the object. The background is used to find the cameras, and the mask is only used for the mesh. |
| **Photogrammetry Object Turntable** | The object turns on a turntable in front of a fixed camera. The background does not move, so it is masked from the start. |
| **Photogrammetry Object Two Sides** | You want the full object, including its bottom. You shoot it twice, once on each side, then the two parts are merged. |

## Set the prompt

1. Select the `ImageDetectionPrompt` node.
2. Write what to look for in its **Prompt** setting, for example `vase` or `shoe`.
3. Compute the node, and check the boxes in the {doc}`Image Viewer </user-guide/2dviewer>`.

`ImageSegmentationBox` then computes a precise mask in each box.

## Two Sides pipeline

The project has two image groups, one for each side.

1. Import the images of the first side in the first group of the Image Gallery.
2. Go to the second group with the arrows of the gallery, and import the images of the second side.
3. Compute the project.

Each side is reconstructed on its own.
The masks remove the background, so the two sides can be matched and merged with `SfMMerge`.
The dense reconstruction then uses all the images.

## Tips for turntables

- Use a plain background with no texture, and light it evenly.
- Do not move the camera or the lights during the capture.
- To set the real size of the object, place [CCTag markers](https://github.com/alicevision/CCTag) on the turntable.
  Then use `SfMTransform` with the markers to scale the scene.
