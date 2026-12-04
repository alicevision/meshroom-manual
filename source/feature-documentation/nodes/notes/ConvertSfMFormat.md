:::{warning}
These notes come from the Meshroom 2023 manual and may be outdated.
:::

- creates abc', 'sfm', 'json', 'ply', 'baf SfM File from SfMData file including the selected Describer Types

This node can be used to convert the sparse point cloud sfm.abc from StructureFromMotion node or the dense point cloud densePointCloud.abc from the Meshing node.
To convert pointclouds to abc, sfm, json, ply, baf, *disable SIFT* and enable the *unknown* Describer Type.

settings


**Input nodes:
StructureFromMotion:output:math:\`Rightarrow\` input:ConvertSfMFormat**

### Can I convert between Openmvg and alicevision SfM formats?
OpenMVG and AliceVision json formats are very similar in the structure
but not compatible right away as openmvg is a data serialization file
among other things.
<https://github.com/alicevision/AliceVision/issues/600>
