# Docker

The Meshroom repository contains scripts to build a Docker image of Meshroom.
The image is built on top of an AliceVision image.
It can be used to run Meshroom on a server, from the command line.

## Build the image

The scripts are in the [docker folder](https://github.com/alicevision/Meshroom/tree/develop/docker) of the Meshroom repository.
They work with Docker or Podman.

```bash
git clone https://github.com/alicevision/Meshroom.git
cd Meshroom
AV_VERSION=<AliceVision version> docker/build-rocky.sh    # or docker/build-ubuntu.sh
```

`AV_VERSION` selects the AliceVision image to start from.
`CUDA_VERSION` (default `12.8.0`) selects its CUDA version.

## Run the image

To use the GPU inside the container, install the [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html).

```bash
docker run --gpus all -it -v /path/to/data:/data <image> bash
```

Inside the container, Meshroom is in `/opt/Meshroom_bundle`.
For example, to run the photogrammetry pipeline:

```bash
/opt/Meshroom_bundle/meshroom_batch -p photogrammetry -i /data/images -o /data/output
```

See {doc}`/command-line/batch` for all the options.

## Extract a bundle

The same scripts can extract a ready-to-use Meshroom folder from the image, with `docker/extract-rocky.sh` or `docker/extract-ubuntu.sh`.
This is how the Linux archives are built.
