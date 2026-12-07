# Multi-camera rig

A rig is a set of cameras fixed together, which take their photos at the same time.
If you tell Meshroom which images come from the same shot of the rig, it uses the fixed position of the cameras in the rig to get a better reconstruction.

Put the images in folders like this:

```text
rig/            a folder whose name starts with "rig"
├── 0/          one folder per camera, numbered from 0
│   ├── DSC_0001.JPG
│   └── DSC_0002.JPG
└── 1/
    ├── DSC_0001.JPG
    └── DSC_0002.JPG
```

Images with the same name in the different camera folders are from the same shot.
In this example, the two `DSC_0001.JPG` images were taken at the same time.
The file names can be anything, but they must be the same in each camera folder.

Import the `rig` folder in Meshroom.
In `CameraInit`, the **Rig** and **Rig Sub-Pose** settings of each image show the rig and the camera.
