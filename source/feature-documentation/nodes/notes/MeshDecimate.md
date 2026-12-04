:::{warning}
These notes come from the Meshroom 2023 manual and may be outdated.
:::

Simplify your mesh to reduce mesh size without changing visual
appearance of the model.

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
