# HDR Panorama Pipeline

- fusion of multi-bracketing LDR images into HDR
- alignment of panorama images
- support for fisheye optics
- automatically estimate fisheye circle or manually edit it
- take advantage of motorized-head file

## Nodes

01. {doc}`/feature-documentation/nodes/CameraInit`
02. {doc}`/feature-documentation/nodes/PanoramaPrepareImages`
03. {doc}`/feature-documentation/nodes/LdrToHdrSampling`
04. {doc}`/feature-documentation/nodes/LdrToHdrCalibration`
05. {doc}`/feature-documentation/nodes/LdrToHdrMerge`
06. {doc}`/feature-documentation/nodes/FeatureExtraction`
07. {doc}`/feature-documentation/nodes/PanoramaInit`
08. {doc}`/feature-documentation/nodes/ImageMatching`
09. {doc}`/feature-documentation/nodes/FeatureMatching`
10. {doc}`/feature-documentation/nodes/PanoramaEstimation`
11. {doc}`/feature-documentation/nodes/SfMTransform`
12. {doc}`/feature-documentation/nodes/PanoramaWarping`
13. {doc}`/feature-documentation/nodes/PanoramaCompositing`
14. {doc}`/feature-documentation/nodes/ImageProcessing`
