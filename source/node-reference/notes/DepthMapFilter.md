:::{warning}
These notes come from the Meshroom 2023 manual and may be outdated.
:::

The original depth maps will not be entirely consistent. Certain depth
maps will claim to see areas that are occluded by other depth maps. The
DepthMapFilter step isolates these areas and forces depth consistency.

settings


**Min Consistent Cameras** lower this value if the Meshing node has 0
depth samples input

**View Output** open output folder and view EXR files
