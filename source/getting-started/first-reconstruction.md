# First reconstruction

This tutorial builds a textured 3D model from a set of photos.
It takes about 15 to 45 minutes, depending on your computer.

## 1. Download the test images

Download the [Monstree dataset](https://github.com/alicevision/dataset_monstree).
It is a set of photos of a tree trunk, known to give a good result.

The dataset has three folders:

| Folder | Images | Use it for |
|---|---|---|
| `full` | 41 | The full reconstruction |
| `mini6` | 6 | A quick test |
| `mini3` | 3 | A very quick test |

## 2. Choose a pipeline

Start Meshroom.
The home page lists the pipelines you can start from.

```{image} /images/getting-started/home-new-project.png
:alt: New Project section of the home page
```

Click a pipeline to create a new project from it:

- **Photogrammetry** if you have an NVIDIA GPU.
- **Photogrammetry Draft** if you do not have an NVIDIA GPU.
  It is faster, but the model is less detailed.

See {doc}`/pipelines/index` for the other pipelines.

## 3. Import the images

Drag and drop the images, or the folder that contains them, into the **Image Gallery** on the top left.
You can also use **File > Import Images** (`Ctrl+I`).

```{image} /images/getting-started/image-gallery.png
:alt: Image Gallery with the Monstree images
```

The number of images is shown at the bottom of the gallery.
A green icon on an image means its camera was recognized.
See {doc}`/user-guide/import-images` if your images do not appear.

## 4. Save the project

Use **File > Save As** (`Ctrl+Shift+S`) to save the project, for example as `monstree.mg`.

Meshroom writes all the results in a `MeshroomCache` folder, next to the project file.
Pick a folder with enough free disk space.

## 5. Start the computation

Click the **Compute** button at the top of the window.

```{image} /images/getting-started/compute-button.png
:alt: Compute button
```

Each node of the graph runs in turn.
A progress bar at the bottom of each node shows its state:

- no color: not computed
- cyan: waiting in the queue
- orange: running
- green: done
- red: error
- pink: stopped

```{image} /images/getting-started/graph-computed.png
:alt: Graph of the Photogrammetry Draft pipeline, all nodes computed
```

If a node fails, select it and open its **Log** tab in the **Node Editor** to see the error.
See {doc}`/user-guide/start` for more details on computing.

## 6. Look at the result

When the `Texturing` node is green, double-click it.
The textured model opens in the **3D Viewer**.

The final files are in the `Texturing` folder of the cache.
Right-click the node and select **Open Folder** to find them.
To copy them to a folder of your choice, add a `CopyFiles` node after `Texturing`, see {doc}`/user-guide/start`.

## Next steps

- Learn the interface in the {doc}`/user-guide/index`.
- Read {doc}`/capturing/capturing` to take good photos of your own objects.
- If the result is not good enough, see {doc}`/faq/reconstruction-parameters/reconstruction-parameters`.
