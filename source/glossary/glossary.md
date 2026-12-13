# Glossary

:::{glossary}
AKAZE
  Feature describer that can be used alongside SIFT; more affine-invariant, it can help on surfaces such as skin.

AliceVision
  Photogrammetric computer vision framework that provides the 3D reconstruction and camera tracking algorithms used by Meshroom.

Attribute
  A setting of a node: an input it reads, or an output it writes.

Backdrop
  A colored frame behind a group of nodes, used to organize the graph.

Cache folder
  The folder where the nodes of a project write their results, `MeshroomCache` by default.

CCTag
  Concentric circles marker. CCTag markers placed in a scene can be detected and used as robust features.

Chunk
  A part of the work of a node. Chunks can be computed one after the other, or at the same time on a render farm.

Dense reconstruction
  The second part of photogrammetry: it computes depth maps and builds the mesh.

Depth map
  An image where each pixel holds the distance between the camera and the scene.

Intrinsics
  The internal parameters of a camera: focal length, sensor size, optical center and lens distortion.

Keyframe
  A frame of a video selected to be reconstructed first, in camera tracking.

Lens grid
  Photos of a checkerboard filling the frame, used to compute the lens distortion.

Node
  One step of the processing in Meshroom. Nodes are connected in a graph.

Pipeline
  A ready-made graph of nodes for one task, saved as a template.

Plugin
  A package that adds nodes, pipelines or render farm submitters to Meshroom.

SfM
  Structure-from-Motion: finds the position of the cameras and a sparse cloud of 3D points from a set of images.

SfMData
  The AliceVision description of a scene: the images, the cameras, their positions and the 3D points.

SIFT
  Scale-Invariant Feature Transform, the default feature describer.

Sparse reconstruction
  The first part of photogrammetry: it finds the cameras and a sparse point cloud.

Submitter
  The program that sends nodes to a render farm.

Template
  A pipeline saved as a `.mgt` file, with nodes and settings but no inputs.
:::
