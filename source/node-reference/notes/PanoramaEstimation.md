:::{warning}
These notes come from the Meshroom 2023 manual and may be outdated.
:::

settings

- **L2 minimization**                                                                                                                                                                                                                          |
| Relative Rotation Method                       | Method for relative rotation :- from essential matrix
- from 
  **homography matrix**                                                                                                                                                                                                                          |
| Refine                                         | Refine camera relative poses, points and optionally internal camera parameter                                                                                                                                            |
| Force Lock of All Intrinsic Camera Parameters. | Force to keep constant all the intrinsics parameters of the cameras (focal length, principal point, distortion if any) during the reconstruction. This may be helpful if the input cameras are already fully calibrated. |
| Verbose Level                                  | ['fatal', 'error', 'warning', 'info', 'debug', 'trace']                                                                                                                                                                  |
| Output Folder                                  | internalFolder                                                                                                                                                                                                           |
| Output SfMData File                            | Path to the output sfmdata file (internalFolder + 'sfmData.abc)                                                                                                                                                          |
