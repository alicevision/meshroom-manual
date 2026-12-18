# Troubleshooting

Click a problem to see how to fix it.

:::{dropdown} A node fails

1. Select the node and open the **Log** tab of the {doc}`Node Editor </user-guide/node-editor>`.
   The error is usually at the end of the log.
2. If the node has several chunks, select the chunk in red on the left of the log.
3. Look for the error message in the [Meshroom issues](https://github.com/alicevision/Meshroom/issues) on GitHub.

Common causes:

- The disk is full: the cache folder needs a lot of space.
- The computer is out of memory: see **Meshing crashes** below.
- An image is corrupted: see {doc}`/faq/image-import-problem/image-import-problem`.
:::

:::{dropdown} Meshroom does not start

- Make sure the archive was fully downloaded and extracted.
- On Windows, see the [SmartScreen warning](/getting-started/install/windows.md#windows-smartscreen-warning).
- On Linux, install the missing system libraries, see {doc}`/getting-started/install/linux`.
- Unset the `ALICEVISION_*` environment variables if they point to another AliceVision installation.
- Start Meshroom from a terminal to read the error messages.
:::

:::{dropdown} "This program needs a CUDA-Enabled GPU"

The `DepthMap` node needs an NVIDIA GPU with CUDA.

- If you have an NVIDIA GPU, install the latest driver.
  Check that your GPU is supported, see {doc}`/getting-started/requirements`.
- On a laptop with two GPUs, set the NVIDIA GPU as the main GPU for Meshroom (NVIDIA Control Panel > Manage 3D Settings).
- If you do not have an NVIDIA GPU, use the **Photogrammetry Draft** pipeline, or send the GPU nodes to another computer with a {doc}`render farm </rendering-farms/submitters>`.
:::

:::{dropdown} DepthMap is too slow

- Increase **Downscale** in `DepthMap`.
  With 2, the images are 2 times smaller in each direction, and the computation is about 4 times faster.
- Reduce **Max Nb Neighbour Cameras**.
  The computation time is proportional to it: going from 10 to 5 makes it about 2 times faster.
  Keep at least 3, and 4 or more for good results.
- Use masks to compute only the object of interest, see {doc}`/pipelines/object`.
:::

:::{dropdown} Meshing crashes

`Meshing` uses a lot of memory on large projects.

- Reduce **Max Points** in `Meshing`, for example to 3 million on a computer with 16 GB of RAM.
- Reduce **Max Input Points**.
- Close the other programs.
:::

:::{dropdown} Nodes stay locked, or "Graph is being computed externally"

When Meshroom is closed or crashes during a computation, some nodes may stay in the waiting or running state.
Meshroom then thinks they are computed somewhere else.

1. Open the menu at the top right of the Graph Editor.
2. Click **Clear Pending Status**.
3. If nodes are still locked, select them and click **Unlock Selected Node**.
4. Compute again.

If it still does not work, right-click the node that stopped and select **Delete Data**.
:::

:::{dropdown} Drag and drop does not work

On Windows, drag and drop is disabled when a program runs as administrator.
Start Meshroom as a normal user.
:::

:::{dropdown} Strange errors with some paths

Avoid special characters and non-ASCII characters (accents, other alphabets) in the paths of Meshroom, of your images and of your projects.
Also avoid very long paths on Windows.
:::

:::{dropdown} Nodes fail without a clear reason on Windows

Some antivirus programs block the programs of Meshroom or slow them down.
Add the Meshroom folder and your project folder to the exceptions of your antivirus.
:::

## Report a problem

If you think you found a bug, open an issue on [GitHub](https://github.com/alicevision/Meshroom/issues).
Give:

- the Meshroom version (**Help > About Meshroom**)
- your operating system and GPU
- the log of the node that fails
- if you can, a small set of images that shows the problem

Test with the [Monstree dataset](https://github.com/alicevision/dataset_monstree) to check that your installation works.
