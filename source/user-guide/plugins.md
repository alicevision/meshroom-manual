# Plugins

A plugin adds nodes, pipelines, menus or render farm submitters to Meshroom.

Meshroom comes with two plugins:

- **AliceVision**: all the photogrammetry, camera tracking, HDR and panorama nodes, and their pipelines.
- **mrGeneral**: general nodes, such as `Backdrop`, `CopyFiles` and the input nodes.

Other plugins are published on [meshroomHub](https://github.com/meshroomHub).
They add new features, often based on machine learning.
They are not included in Meshroom because they are large and have their own requirements.

## Plugin Manager

Click the puzzle button at the top right of the main window, or **Plugin Manager** on the home page, to open the Plugin Manager.

```{image} /images/user-guide/plugin-manager.png
:alt: Plugin Manager with the details of the mrSegmentation plugin
```

- The **Plugin List** shows the installed plugins and the plugins you can install.
  Use the search field and the **Installed** and **Available** filters to find a plugin.
  Click the refresh button to download the latest list.
- Click a plugin to see its **details**: description, version, requirements and license.
- Click **Install**, **Update** or **Remove**.
  To install a specific version, use the [command line](#command-line).
- The **Tasks** area shows the progress of the installations.

After a change, restart Meshroom to load the plugins.
Meshroom asks you to save your project first.

Plugins are installed in the `plugins` folder, next to the Meshroom executable.
Meshroom downloads the Python packages each plugin needs and installs them in the plugin folder.

:::{warning}
Read the **Requirements** of a plugin before installing it.
Many plugins need a recent NVIDIA GPU with a lot of memory.
:::

## Command line

The `meshroom_plugins` command does the same as the Plugin Manager.

```bash
meshroom_plugins list --available        # plugins you can install
meshroom_plugins install mrSegmentation  # install the latest version
meshroom_plugins install mrSegmentation=v1.6.0
meshroom_plugins update mrSegmentation
meshroom_plugins remove mrSegmentation
```

See {doc}`/command-line/index` for all the commands.

## Plugin types

The **Type** column of the Plugin Manager shows how a plugin is loaded.

| Type | How it is loaded |
|---|---|
| built-in | Included in Meshroom. |
| local | Installed with the Plugin Manager or `meshroom_plugins`, in the `plugins` folder. |
| path | Loaded from a folder set in the `MESHROOM_PLUGINS_PATH` environment variable. |
| rez | Loaded from a [Rez](https://github.com/AcademySoftwareFoundation/rez) package set in `MESHROOM_REZ_PLUGINS`. |

### Install a plugin from a folder

To use a plugin that is not in the Plugin Manager, for example one you downloaded or wrote yourself:

- copy its folder into the `plugins` folder of Meshroom, or
- add its folder to the `MESHROOM_PLUGINS_PATH` environment variable.
  Separate several folders with `;` on Windows and `:` on Linux.

  ```bash
  export MESHROOM_PLUGINS_PATH=/path/to/myPlugin:$MESHROOM_PLUGINS_PATH
  ```

If the plugin needs Python packages, create a virtual environment named `venv` in the plugin folder and install them there.
Meshroom uses it to compute the nodes of the plugin.

### Plugin registries

The list of plugins you can install comes from a registry.
The default one is the [meshroomHub registry](https://github.com/meshroomHub/pluginRegistry).
A studio can publish its own registry and add it with:

```bash
meshroom_plugins registry add https://example.com/path/to/registry.json
```

## Available plugins

These plugins are in the meshroomHub registry, so you can install them from the Plugin Manager.

| Plugin | What it adds | Requirements |
|---|---|---|
| mrSegmentation | Segmentation and matting nodes: object detection from a text prompt, masks with Segment Anything (SAM). Needed by the **Photogrammetry Object** pipelines. | NVIDIA GPU with CUDA 12.4 or newer |
| mrDepthEstimation | Depth estimation from a single image. | |
| mrPhotometricStereo | Photometric stereo: normal and albedo maps from images lit by known lights. | |
| mrSDMUniPS | SDM-UniPS universal photometric stereo. | NVIDIA GPU, RTX 20 series or newer |
| mrUniMSPS | Uni-MS-PS universal photometric stereo. | NVIDIA GPU, RTX 20 series or newer |
| mrLINOUniPS | LINO universal photometric stereo. | NVIDIA GPU, RTX 30 series or newer |
| mrLedGetter | Self-calibrated near-light photometric stereo (LED-getter). | NVIDIA GPU with CUDA 12 (slow on CPU) |
| mrOpenRNb | Open-RNb neural surface reconstruction. | NVIDIA GPU with CUDA 12.4 or newer |
| mrRNbNeuS2 | RNb-NeuS2 neural surface reconstruction from normal and reflectance maps. | NVIDIA GPU with CUDA 12 |
| mrMicMac | MicMac photogrammetry nodes. | MicMac 1.2.0 installed |
| mrEngravingSeg | Segmentation of engravings. | TensorFlow 2.15 |
| pyalicevisionlib | Python tools for AliceVision: camera handling, mesh evaluation, visualization. Used by other plugins. | |

The Plugin Manager always shows the latest list, with the exact requirements of each plugin.

### Other meshroomHub plugins

These plugins are published on [meshroomHub](https://github.com/meshroomHub) but are not in the registry yet.
Download them and install them from a folder, as described above.

| Plugin | What it adds |
|---|---|
| [mrGSplat](https://github.com/meshroomHub/mrGSplat) | Gaussian splatting from a photogrammetry reconstruction. |
| [mrRomatch](https://github.com/meshroomHub/mrRomatch) | RoMa dense feature matching. Needed by the **Camera Tracking Roma** pipeline. |
| [mrIntrinsicImageDecomposition](https://github.com/meshroomHub/mrIntrinsicImageDecomposition) | Depth, normal and material estimation from images (MoGe, Depth Anything, Depth Pro). Needed by the **Camera Tracking Depth** pipeline. |
| [mrBlenderSfmRenderer](https://github.com/meshroomHub/mrBlenderSfmRenderer) | `ScenePreview`: renders the reconstruction with Blender. Used by the camera tracking pipelines. |
| [mrDenseMotion](https://github.com/meshroomHub/mrDenseMotion) | Optical flow estimation. |
| [mrDeblurring](https://github.com/meshroomHub/mrDeblurring) | Video deblurring. |
| [mrGeolocation](https://github.com/meshroomHub/mrGeolocation) | GPS extraction and download of geographic models. |
| [mrSubmitters](https://github.com/meshroomHub/mrSubmitters) | Render farm submitters, such as Pixar Tractor. See {doc}`/rendering-farms/submitters`. |
