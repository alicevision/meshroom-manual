# Image Gallery

The Image Gallery shows the input images of the project.

## Import images

Drag and drop images, or folders of images, into the Image Gallery.
You can also use **File > Import Images** (`Ctrl+I`).

Meshroom reads the metadata of each image (camera model, focal length, lens) to set up the cameras.
It also accepts videos: each frame becomes an image.
See {doc}`supported-formats` for the file formats.

:::{note}
If your images do not appear, or show a red camera icon, see {doc}`/faq/image-import-problem/image-import-problem`.
:::

## Grid and list views

::::{grid} 2

:::{grid-item}
```{image} /images/user-guide/image-gallery-grid.png
:alt: Image Gallery as a grid
```
:::

:::{grid-item}
```{image} /images/user-guide/image-gallery-list.png
:alt: Image Gallery as a list
```
:::

::::

Click the list button at the top of the gallery to switch between the grid and the list.
Use the slider at the bottom right to change the size of the thumbnails.
Click the search button to filter the images by name.

Click an image to display it in the {doc}`Image Viewer <2dviewer>`.
`Ctrl` + click and `Shift` + click select several images.

## Icons on the images

Each image has two icons.

The icon at the top left shows how well the camera is known:

| Color | Meaning |
|---|---|
| Green | The camera is known: calibrated, or found in the sensor database. |
| Yellow | The focal length is approximated: the sensor size of the camera is unknown. |
| Orange or red | The camera is unknown. The reconstruction may fail. |

Hover the icon to see the camera details.
To fix a yellow or red icon, add your camera to the sensor database, see [Sensor database](#sensor-database).

The camera icon at the top right shows if the camera was found by the reconstruction:
green when it was reconstructed, red when it was not.

## Filters

```{image} /images/user-guide/image-gallery-footer.png
:alt: Footer of the Image Gallery
```

The buttons at the bottom of the gallery show:

- the number of input images
- the number of reconstructed cameras
- the number of cameras that were not reconstructed
- the number of different camera models (intrinsics)

Click one of the first three buttons to show only these images.
For example, show only the images that were not reconstructed, to find what is wrong with them.

## Image menu

Right-click an image to:

- **Show Containing Folder** in your file manager
- **Remove Selected Image** or **Remove All Images** from the project
- **Define As Center Image**: use this camera to set the center of the scene
- **SfM: Define Initial Pair**: choose the two images used to start the reconstruction (A and B)

## Image groups

A project can have several groups of images, one for each `CameraInit` node.
For example, the **Photogrammetry Object Two Sides** pipeline uses one group for each side of the object.

When there are several groups, arrows appear in the header of the gallery.
Use them, or `Alt` + left and right arrows, to go from one group to the other.

## Sensor database

Meshroom needs the sensor width of the camera to compute the focal length in pixels.
It finds it in the sensor database, from the camera model written in the image metadata.

If your camera is missing:

1. Open the menu of the gallery (three dots) and select **Edit Sensor Database...**.
2. Click the button to open the database file in a text editor.
3. Add a line with the brand, the model and the sensor width in mm, then save.
4. Click **Update Intrinsics** to read the database again.

Please also add your camera to the [shared sensor database](https://github.com/alicevision/sensordb), so others can use it.

## Advanced options

In the menu of the gallery, **Advanced > Display View IDs** shows the internal number of each image.
These numbers are used in logs and in some node settings.
