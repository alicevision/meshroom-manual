# Related projects

## AliceVision projects

[AliceVision](https://github.com/alicevision/AliceVision)
: The computer vision framework behind Meshroom: all the photogrammetry, camera tracking, HDR and panorama algorithms.

[QtAliceVision](https://github.com/alicevision/QtAliceVision)
: The Qt plugins that display images, features, point clouds and curves in Meshroom.

[Sensor database](https://github.com/alicevision/sensordb)
: The list of camera sensor sizes used by Meshroom.
  Add your camera there if it is missing.

[CCTag](https://github.com/alicevision/CCTag)
: Markers made of concentric circles, that Meshroom can detect with a sub-pixel precision even in difficult conditions.
  Use them to scale a scene, for example on a turntable.
  Print the markers from the [markersToPrint](https://github.com/alicevision/CCTag/tree/develop/markersToPrint) folder, keep the margins, and place them on a flat surface.
  See the paper: *Detection and Accurate Localization of Circular Fiducials under Highly Challenging Conditions*, L. Calvet, P. Gurdjos, C. Griwodz and S. Gasparini, CVPR 2016.

[PopSift](https://github.com/alicevision/popsift)
: A GPU implementation of the SIFT feature extraction, used by `FeatureExtraction` on NVIDIA GPUs.

[ScanRig](https://github.com/alicevision/ScanRig)
: A scanning rig with controlled lights, for photogrammetry and photometric stereo.

[Monstree dataset](https://github.com/alicevision/dataset_monstree)
: A small set of photos to test Meshroom.

## Plugins

[meshroomHub](https://github.com/meshroomHub)
: The plugins for Meshroom: segmentation, Gaussian splatting, depth estimation, photometric stereo, render farm submitters and more.
  See {doc}`/user-guide/plugins`.
