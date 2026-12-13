# macOS

There is no official Meshroom build for macOS.

AliceVision can be built on macOS (Apple Silicon and Intel).
Most nodes work, but macOS has no NVIDIA GPU, so nodes that need CUDA, such as `DepthMap`, are not available.
Use the **Photogrammetry Draft** pipeline to build a mesh without depth maps.

If you want to try, follow [INSTALL_macOS.md](https://github.com/alicevision/AliceVision/blob/develop/INSTALL_macOS.md) in the AliceVision repository, then [INSTALL.md](https://github.com/alicevision/Meshroom/blob/develop/INSTALL.md) in the Meshroom repository.

This page will be completed when macOS support is official.
