# Environment variables

Environment variables change how Meshroom works without changing its files.
Most users do not need them: the Meshroom archives set up everything from their folder layout.

Set a variable before starting Meshroom.
For a list of several folders, separate them with `;` on Windows and `:` on Linux.

```bash
export MESHROOM_PLUGINS_PATH=/path/to/myPlugin
./Meshroom
```

Run `Meshroom --env-help` to list the Meshroom variables with their default values.

## Plugins, nodes and pipelines

| Variable | What it does |
|---|---|
| `MESHROOM_PLUGINS_PATH` | Folders of plugins to load. See {doc}`/user-guide/plugins`. |
| `MESHROOM_USER_PLUGINS_PATH` | Same, for user plugins. Their nodes show a badge in the Graph Editor. |
| `MESHROOM_REZ_PLUGINS` | Rez plugins, as `package-version=/path/to/package/root`. |
| `MESHROOM_USER_REZ_PLUGINS` | Same, for user Rez plugins. |
| `MESHROOM_LOCAL_PLUGINS` | Turn the Plugin Manager on or off. Default: on. |
| `MESHROOM_LOCAL_PLUGINS_PATH` | Folder of the plugins installed with the Plugin Manager. Default: `plugins` next to the executable. |
| `MESHROOM_UV_PATH` | Path to the `uv` program used to install the dependencies of plugins. |
| `MESHROOM_NODES_PATH` | Folders of nodes to load, without a plugin. |
| `MESHROOM_PIPELINE_TEMPLATES_PATH` | Folders of pipeline templates to load. |
| `MESHROOM_SUBMITTERS_PATH` | Folders of render farm submitters to load. |

## Computation and render farms

| Variable | What it does |
|---|---|
| `MESHROOM_DEFAULT_PIPELINE` | Pipeline used for new projects when Meshroom starts with images to import. |
| `MESHROOM_DEFAULT_SUBMITTER` | Submitter selected by default. See {doc}`/rendering-farms/submitters`. |
| `MESHROOM_SUBMIT_LABEL` | Name of the jobs sent to a render farm. Default: `[Meshroom] {projectName}`. |
| `MR_LOCAL_FARM_PATH` | Folder of the local farm. Default: `~/.local_farm`. |
| `MESHROOM_TEMP_PATH` | Folder for temporary files. |
| `MESHROOM_VERBOSE` | Level of the messages: `fatal`, `error`, `warning`, `info`, `debug` or `trace`. |

## Interface

| Variable | What it does |
|---|---|
| `MESHROOM_THUMBNAIL_DIR` | Folder where the thumbnails of the images are stored. |
| `MESHROOM_MAX_THUMBNAILS_ON_DISK` | Maximum number of thumbnails kept on disk. |
| `MESHROOM_USE_SEQUENCE_PLAYER` | Show the Sequence Player in the Image Viewer. Default: on. |
| `MESHROOM_CHECK_NEW_RELEASE` | Check on GitHub at startup if a newer version of Meshroom is available. Default: on. Set it to `0` to turn it off. |
| `MESHROOM_BUSYINDICATOR_SHADER` | File name of the compiled shader (`.qsb`) that draws the busy indicator, in `meshroom/ui/qml/Controls/shaders/`. |
| `MESHROOM_USE_8BIT_VIEWER` | Use an 8-bit Image Viewer instead of the default floating-point one. |

## AliceVision

These variables tell the AliceVision nodes where to find their data files.
By default, they are found in the `aliceVision/share/aliceVision` folder of Meshroom.

| Variable | What it does |
|---|---|
| `ALICEVISION_ROOT` | Folder of the AliceVision installation. |
| `ALICEVISION_SENSOR_DB` | Sensor database file (`cameraSensors.db`). See {doc}`/user-guide/import-images`. |
| `ALICEVISION_VOCTREE` | Vocabulary tree file, used by `ImageMatching`. |
| `ALICEVISION_COLOR_PROFILE_DB` | Folder of camera color profiles (DCP), for RAW images. |
| `ALICEVISION_LENS_PROFILE_INFO` | Folder of lens profiles (LCP), for lens correction. |
| `ALICEVISION_OCIO` | OpenColorIO configuration file. |
| `ALICEVISION_SPHERE_DETECTION_MODEL` | Model used by `SphereDetection`. |
| `ALICEVISION_COLORCHARTDETECTION_MODEL_FOLDER` | Models used by `ColorCheckerDetection`. |
| `ALICEVISION_RANDOM_SEED` | Fixed seed for the random numbers, to get the same results at each run. |

:::{warning}
If these variables are set on your computer for another AliceVision installation, Meshroom uses them instead of its own files.
Unset them if you see unexpected errors.
:::
