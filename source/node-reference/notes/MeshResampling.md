:::{warning}
These notes come from the Meshroom 2023 manual and may be outdated.
:::

Reducing number of faces while trying to keep overall shape, volume and
boundaries You can specify a fixed, min, max Vertices number.

This is different from MeshDecimate!

Resampling
`https://users.cg.tuwien.ac.at/stef/seminar/MeshResamplingMerge1901.pdf`

### Comparison MeshDecimate and MeshResampling
```{image} /images/nodes/compare-resampling-decimate.jpg
:target: /images/nodes/compare-resampling-decimate.jpg
```

MeshDecimate kills vertices to reduce the density, so the vertices at the end already exist in the original mesh.
MeshResampling will recreate vertices on the surface with a uniform density, so there is no common vertice with the original mesh.

### Flip Normals
```{image} /images/nodes/flip-normals.jpg
:target: /images/nodes/flip-normals.jpg
```
