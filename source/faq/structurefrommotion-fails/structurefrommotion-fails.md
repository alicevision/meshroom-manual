# Cameras are not reconstructed

Sometimes the sparse reconstruction (`SfMExpanding`, or `StructureFromMotion` in the Legacy pipelines) fails, or finds only some of the cameras.
The counters at the bottom of the {doc}`Image Gallery </user-guide/import-images>` show how many cameras were reconstructed.

Common causes:

- Not enough overlap between the images.
  See {doc}`/capturing/capturing`.
- Surfaces with few details: white walls, glass, water, shiny objects.
- Moving objects or people in the images.
- An unknown camera, see {doc}`/faq/image-import-problem/image-import-problem`.

Things to try:

- In `FeatureExtraction`, set **Describer Density** to `high` or `ultra` to find more feature points.
- Add `akaze` to **Describer Types** in `FeatureExtraction`, and in the nodes after it that have this setting.
- Turn on **Guided Matching** in `FeatureMatching`.
  It finds more matches but is slower: use it for small sets of images.
- Choose the first two images yourself: right-click an image in the Image Gallery and select **SfM: Define Initial Pair**.

More features are not always better: too many unreliable points can create wrong matches.
See {doc}`/faq/reconstruction-parameters/reconstruction-parameters` for more settings.
