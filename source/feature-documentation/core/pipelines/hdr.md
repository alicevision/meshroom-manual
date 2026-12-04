# HDR Panorama Pipeline

- fusion of multi-bracketing LDR images into HDR
- alignment of panorama images
- support for fisheye optics
- automatically estimate fisheye circle or manually edit it
- take advantage of motorized-head file

## Nodes

01. {doc}`/node-reference/CameraInit`
02. {doc}`/node-reference/PanoramaPrepareImages`
03. {doc}`/node-reference/LdrToHdrSampling`
04. {doc}`/node-reference/LdrToHdrCalibration`
05. {doc}`/node-reference/LdrToHdrMerge`
06. {doc}`/node-reference/FeatureExtraction`
07. {doc}`/node-reference/PanoramaInit`
08. {doc}`/node-reference/ImageMatching`
09. {doc}`/node-reference/FeatureMatching`
10. {doc}`/node-reference/PanoramaEstimation`
11. {doc}`/node-reference/SfMTransform`
12. {doc}`/node-reference/PanoramaWarping`
13. {doc}`/node-reference/PanoramaCompositing`
14. {doc}`/node-reference/ImageProcessing`
