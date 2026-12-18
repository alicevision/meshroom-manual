# Image Viewer

The Image Viewer shows the selected image of the {doc}`Image Gallery <import-images>`, or the images computed by a node.

To display the images computed by a node, double-click the node in the Graph Editor.
Use the list in the toolbar to choose which output of the node to display, or **Image Gallery** to go back to the input images.
Press `S` to switch between the two.

## Move around

| Action | Mouse or key |
|---|---|
| Pan | Middle mouse button, or `Shift` + left mouse button |
| Zoom | Mouse wheel |
| Zoom to 100%, or fit the image | Double-click |
| Context menu | Right mouse button |

## Color controls

```{image} /images/user-guide/viewer2d-top.png
:alt: Color controls at the top of the Image Viewer
```

The bar at the top changes how the image is displayed.
It does not change the image itself.

- **Channels**: show all the channels (`rgba`) or one of them.
  Press `R`, `G`, `B` or `A` to show only the red, green, blue or alpha channel.
- **Gain**: make the image brighter or darker.
  Click the name to reset it.
- **γ**: apply a gamma.
  Click the name to reset it.
- **x, y and color**: hover the image to read the position and the value of a pixel.

## Toolbar

```{image} /images/user-guide/viewer2d-toolbar.png
:alt: Toolbar at the bottom of the Image Viewer
```

Hover a button to see its name.
Some buttons only appear when the displayed node can use them.

| Button | Action |
|---|---|
| Zoom | The current zoom. Click it to fit the image in the viewer. Right-click it to choose a zoom level. |
| Alpha Background | Show a checkerboard behind transparent pixels. |
| Image Histogram | Show the histogram of the image. |
| Vector Scope | Show the colors of the image on a color wheel. |
| Waveform | Show the brightness of each column of the image. |
| Lens Distortion Viewer | Show the lens distortion computed by a node. |
| Panorama Viewer | Show the images placed on a sphere, for the panorama pipelines. |
| Display Features | Show the feature points found in the image, and which ones were used in the reconstruction. |
| Add Shapes | Draw shapes or survey points on the image, for nodes that use them. |
| View Depth Map in 3D | Show the depth map of a `DepthMap` node as a point cloud in the 3D Viewer. It uses a lot of memory. |
| StructureFromMotion Statistics | Show the reprojection errors and the number of points of the image. |
| StructureFromMotion Global Statistics | Show the statistics of all the images. |
| Image Metadata | Show the metadata of the image, such as the camera model, the exposure and the GPS position. Shortcut: `I`. |

Other buttons appear for some pipelines: fisheye circle, color checker and camera response function.
For photometric stereo results, **Display Phong Lighting** shows the normal and albedo maps with a light you can move with the light controller.

## Sequence Player

```{image} /images/user-guide/sequence-player.png
:alt: Sequence Player
```

The Sequence Player plays the images of the gallery, or of a node output, as a video.
The frames are in the same order as in the gallery, and the player follows the image you select there.
Use it for videos and image sequences, for example in camera tracking.

- `Space` plays and pauses.
- The arrows go to the previous or next frame.
- Drag the timeline to go to a frame.
- Set the frame rate (FPS) and turn on **Repeat** to loop.
- Turn on the sync buttons to update the feature points or the 3D Viewer at each frame.

The player keeps the images in memory to play them faster.
The settings button shows how much memory it uses.

## Text Viewer

Some nodes write text files, such as reports or JSON files.
Open them in the **Text Viewer** panel, from the **View** menu.
