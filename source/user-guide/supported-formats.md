# Supported formats

## Images

Meshroom reads images with [OpenImageIO](https://github.com/AcademySoftwareFoundation/OpenImageIO).

| Type | Extensions |
|---|---|
| Common | `.jpg`, `.jpeg`, `.png`, `.tif`, `.tiff`, `.webp`, `.bmp`, `.gif`, `.tga`, `.heic`, `.heif`, `.avif` |
| HDR | `.exr`, `.hdr` |
| RAW | `.cr2`, `.cr3`, `.nef`, `.arw`, `.dng`, `.raf`, `.rw2`, `.orf`, `.pef`, `.srw`, `.iiq`, and most other camera RAW formats |
| Other | `.dpx`, `.cin`, `.jp2`, `.psd`, `.ppm`, `.sgi` and more |

:::{tip}
With RAW images, Meshroom can apply the color profile and the lens correction of the camera, if they are in the camera databases.
To convert RAW images, use the **Raw Image Conversion** pipeline.
:::

## Videos

`.mp4`, `.mov`, `.avi`, `.mkv`, `.webm`, `.mpg`, `.mpeg`, `.m2v`, `.m4v`, `.wmv`, `.ogv`, `.ogg`, `.mxf`, `.qt`

Each frame of a video is used as an image.
For camera tracking, the `KeyframeSelection` node picks the frames to use.

## 3D files

| Format | Read by Meshroom | Written by Meshroom |
|---|---|---|
| Alembic (`.abc`) | Cameras and points, in the 3D Viewer | Cameras and points (`ConvertSfMFormat`), animated cameras (`ExportAlembic`) |
| USD (`.usda`) | Cameras and points, in the 3D Viewer | Cameras and points, meshes (`ExportUSD`, `ExportMeshUSD`) |
| SfMData (`.sfm`, `.json`) | Cameras and points, in the 3D Viewer | Cameras and points |
| OBJ (`.obj`) | Meshes, in the 3D Viewer | Meshes (`Texturing`, `MeshFiltering`...) |
| glTF (`.gltf`, `.glb`) | Meshes (`.glb`), in the 3D Viewer | Meshes (`ConvertMesh`) |
| FBX, STL, PLY | | Meshes (`ConvertMesh`) |
| PLY | | Point clouds (`ConvertSfMFormat`) |
| E57 | LiDAR scans (`ImportE57`) | |
| COLMAP | | Cameras and points (`ExportColmap`) |

**SfMData** is the AliceVision description of a scene: cameras, their positions, and the 3D points.
Most nodes read and write it.
Meshroom uses USD (`.usda`) by default for it, and Alembic or JSON (`.sfm`) in older projects.

## Other files

| File | Content |
|---|---|
| `.mg` | Meshroom project |
| `.mgt` | Pipeline template |
| `.exr` in a `DepthMap` folder | Depth maps, also viewable in the Image Viewer |
| `.xml` | Motorized panoramic head file, for the panorama pipelines |
| `.desc`, `.feat` | Feature points of an image |
| `.txt` in a `FeatureMatching` folder | Matches between images |
