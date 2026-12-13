# Texturing after retopology

You can compute the texture of a mesh you edited in another program, for example after a retopology or a new UV unwrap.

The edited mesh must stay at the same place: do not move, rotate or scale it.

1. Export the mesh from your 3D program as OBJ.
2. In Meshroom, right-click the `Texturing` node and select **Duplicate Node(s)**.
3. On the new `Texturing` node, right-click the edge connected to **Mesh** and select **Remove Edge**.
4. Set **Mesh** to the path of your OBJ file.
5. Compute the new `Texturing` node.

```{image} retopo.jpg
:alt: Graph with a second Texturing node using an external mesh
```

If your mesh has UVs, Meshroom uses them.

To fill the empty parts of the texture with colors, set **Padding** to 0 and turn on **Fill Holes**.
