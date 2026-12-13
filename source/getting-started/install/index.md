# Getting Meshroom

Meshroom is distributed as a ready-to-use archive for Windows and Linux.
There is no installer: extract the archive in any folder and run Meshroom from there.

## Releases

Download the latest release from the [Meshroom releases page](https://github.com/alicevision/Meshroom/releases).
The release notes list what is new in each version.

Each release archive contains:

- the Meshroom application
- the {doc}`command line tools </command-line/index>`, such as `meshroom_batch`
- AliceVision, with its nodes and pipeline templates
- the image and 3D viewer plugins
- a Python interpreter, used to run Python nodes

## Nightly builds

A nightly build is made every day from the latest development version.
Use it to try new features before the next release, or to check if a bug is already fixed.

:::{warning}
Nightly builds may be unstable.
Do not use them for production work.
A project saved with a nightly build may not open in an older release.
:::

Download it from the [nightly release page](https://github.com/alicevision/Meshroom/releases/tag/nightly).
There are two archives per platform:

| Archive | Content |
|---|---|
| `Meshroom-<date>-<os>-full` | Meshroom with AliceVision and the viewer plugins. **Pick this one in most cases.** |
| `Meshroom-<date>-<os>` | Meshroom only, without AliceVision. Use it if you have your own AliceVision installation, or if you only use Meshroom with other plugins. |

## Folder content

```text
Meshroom-<version>/
├── Meshroom             GUI (Meshroom.exe on Windows)
├── meshroom_batch       command line tools (meshroom_compute, meshroom_plugins, ...)
├── lib/                 Meshroom and its Python dependencies
├── aliceVision/         AliceVision: programs, nodes and pipeline templates
├── qtPlugins/           image and 3D viewer plugins
├── python/              Python interpreter used to run Python nodes
└── plugins/             plugins you install (created on first install)
```

Meshroom finds AliceVision and the viewer plugins from this folder layout.
You do not need to set any environment variable.

:::{note}
Environment variables already set on your computer take priority.
If `ALICEVISION_ROOT`, `ALICEVISION_SENSOR_DB` or `ALICEVISION_VOCTREE` point to another AliceVision installation, unset them.
:::

## Platform instructions

```{toctree}
:maxdepth: 1

windows
linux
osx
docker
```

## From the sources

To build Meshroom yourself, follow [INSTALL.md](https://github.com/alicevision/Meshroom/blob/develop/INSTALL.md) in the Meshroom repository.
