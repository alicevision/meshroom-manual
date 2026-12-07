# Print your model

A photogrammetry mesh usually needs some work before it can be 3D printed:

1. Remove the parts you do not need, such as the ground.
2. Close the holes, so the mesh is watertight.
3. Scale it to its real size.
   Meshroom does not know the real size unless you use markers, such as CCTags.
4. Export it as STL or OBJ, with the `ConvertMesh` node or your 3D software.

Programs such as Blender or MeshLab can do these steps, see {doc}`/more/view-edit/view-edit`.
