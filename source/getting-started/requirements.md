# Requirements

Meshroom runs on Windows and Linux.
There is no official macOS build: see {doc}`/getting-started/install/osx`.

## Hardware

| | Minimum | Recommended |
|---|---|---|
| Operating system | Windows 10 (64-bit), Linux x86_64 (glibc 2.35 or newer, for example Ubuntu 22.04 or Rocky Linux 9) | Same |
| CPU | Recent Intel or AMD CPU | 8 cores or more |
| RAM | 16 GB | 32 GB or more |
| GPU | None (only for some pipelines, see below) | Recent NVIDIA GPU with 8 GB of memory or more |
| Disk | 10 GB for Meshroom, plus space for your projects | Fast SSD with 100 GB or more free |

A project can use a lot of disk space.
Each node writes its results in the project's cache folder.
Plan several GB for a few hundred images.

## NVIDIA GPU and CUDA

Some nodes need an NVIDIA GPU with CUDA.
The most important one is `DepthMap`, which is part of the default {doc}`photogrammetry pipeline </pipelines/photogrammetry>`.

- Install the latest NVIDIA driver for your GPU.
  You do not need to install the CUDA toolkit: Meshroom already includes the CUDA libraries it needs.
- The release notes give the CUDA version used to build Meshroom.
  Your GPU must be supported by this CUDA version.
  For example, CUDA 12 supports GPUs from the GTX 900 series and newer, and CUDA 13 supports GPUs from the RTX 20 and GTX 16 series and newer.
- You can check the generation of your GPU on the [NVIDIA CUDA GPUs page](https://developer.nvidia.com/cuda-gpus).

## Without an NVIDIA GPU

You can still use Meshroom without an NVIDIA GPU:

- The **Photogrammetry Draft** pipeline builds a mesh without depth maps.
  It runs on the CPU only.
  The result is less detailed than with the default pipeline.
- Most other pipelines run on the CPU, for example camera tracking, HDR and panorama.
- You can send the GPU nodes to another computer or to a render farm.
  See {doc}`/rendering-farms/submitters`.

:::{note}
Some plugins have their own requirements, for example a GPU with a lot of memory for machine learning models.
Check the plugin description in the {doc}`Plugin Manager </user-guide/plugins>`.
:::
