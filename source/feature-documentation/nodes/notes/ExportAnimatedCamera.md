:::{warning}
These notes come from the Meshroom 2023 manual and may be outdated.
:::

ExportAnimatedCamera creates an Alembic animatedCamera.abc file from SFMData (e.g. for use in 3D Compositing software)

The Animated Camera export feature is not optimized at the moment and requires a sequence of images with corresponding names (1-n) located in a single folder. Unstructured images, naming conventions, and other folder structures will not work properly.

The UV maps exported by Meshroom can be used to remove lens distortion of input images in other compositing applications.

settings


SFM to ExportAnimatedCamera Details:
<https://www.youtube.com/watch?v=1dhdEmGLZhY>
