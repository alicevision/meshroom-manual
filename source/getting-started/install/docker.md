# Docker

An official docker image of Meshroom can be found on [Docker Hub](https://hub.docker.com/r/alicevision/meshroom).
The relevant Dockerfile can be found in the [docker directory of the sources](https://github.com/alicevision/Meshroom/tree/develop/docker)

The image is based on the NVIDIA docker which needs to be installed.
You can follow the official NVIDIA tutorial [here](<https://github.com/nvidia/nvidia-docker/wiki/Installation-(version-2.0)>).

To execute the docker image:

```bash
docker pull alicevision/meshroom
docker run -it --runtime=nvidia meshroom
```
