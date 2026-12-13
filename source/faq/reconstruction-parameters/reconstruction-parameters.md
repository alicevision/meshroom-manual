# Reconstruction settings

The default settings work well for most datasets.
Many settings are there for research and testing, and you do not need them.
This page lists the few settings that are worth changing.

First, check how many cameras were reconstructed: see the counters at the bottom of the {doc}`Image Gallery </user-guide/import-images>`.
If many cameras are missing, start with the sparse reconstruction.
If the cameras are fine but the mesh is not, go to the dense reconstruction.

## Sparse reconstruction

| Node | Setting | What to do |
|---|---|---|
| `FeatureExtraction` | **Describer Density** | Set it to `high` to find more points, if you have less than about 300 images. With very few images (less than 50), try `ultra`. It is slower. |
| `FeatureExtraction` | **Describer Types** | Add `akaze` to `sift`. It can help on some surfaces, such as skin, and when the images have few connections. |
| `FeatureMatching` | **Guided Matching** | Turn it on to find more matches, in particular on repeated patterns. It is slower. |
| `FeatureMatching` | **Minimal 2D Motion** | On a turntable, set it to 2 pixels to ignore the points of the background that do not move. |
| `TracksBuilding` | **Min Input Track Length** | Set it to 3 or 4 to keep only the points seen in many images. It makes the reconstruction more robust, but finds fewer cameras. |

**Describer types** must be the same in all the nodes that have this setting: `FeatureExtraction`, `FeatureMatching`, `TracksBuilding` and the SfM nodes.
Use several types together for difficult datasets.

See also {doc}`/faq/structurefrommotion-fails/structurefrommotion-fails`.

## Dense reconstruction

| Node | Setting | What to do |
|---|---|---|
| `DepthMap` | **Downscale** | Set it to 1 for more details if your images are not too large. The computation is about 4 times longer. A higher value is faster and less detailed. |
| `DepthMap` | **Max Nb Neighbour Cameras** | Reduce it to go faster: the time is proportional to it. Keep at least 3. |
| `DepthMapFilter` | **Min Consistent Cameras** and **Min Consistent Cameras Bad Similarity** | If the mesh has many holes because the images are blurry or not dense enough, set them to 2 and 3. |
| `Meshing` | **Max Points** | Reduce it if `Meshing` runs out of memory (for example with 16 GB of RAM). Increase it for a more detailed mesh. |
| `MeshFiltering` | **Filter Large Triangles Factor** | Change it to fill holes, or to remove large triangles. |
| `MeshFiltering` | **Keep Only The Largest Mesh** | Turn it off to keep the small separate parts of the mesh. |
| `Texturing` | **Texture Downscale** | Set it to 1 for a sharper texture. |
| `Texturing` | **Texture Side** | Size of each texture image, for example 4096 or 8192. |

## Reconstruct only part of the scene

- Use masks to ignore the background, see {doc}`/pipelines/object`.
- In `Meshing`, turn on **Custom Bounding Box** and move the box in the {doc}`3D Viewer </user-guide/3dviewer>` to keep only what is inside.
