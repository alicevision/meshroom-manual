# Large datasets

> Can I use Meshroom with more than 1000 images?

Yes.
The computation time grows about linearly with the number of images.

- The images must overlap well, see {doc}`/capturing/capturing`.
- In `Meshing`, **Max Input Points** and **Max Points** limit the number of points used to build the mesh.
  Increase them for more details if you have enough RAM, or reduce them if `Meshing` runs out of memory.
- Use a {doc}`render farm </rendering-farms/submitters>`: many nodes are split into chunks that can run on several computers at the same time.
