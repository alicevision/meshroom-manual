# 3D Viewer

The 3D Viewer shows the 3D results of the project: cameras, point clouds and meshes.

```{image} /images/user-guide/viewer3d.png
:alt: 3D Viewer with a textured mesh, its point cloud and the cameras around it
```

To load the result of a node, double-click the node in the Graph Editor.
For example, double-click `StructureFromMotion` to see the cameras and the sparse point cloud, or `Texturing` to see the textured mesh.

You can also drag and drop 3D files into the viewer: cameras and points as Alembic (`.abc`), USD (`.usda`) or SfMData (`.sfm`) files, meshes as OBJ or GLB files, and depth maps as EXR files.

## Move around

Click in the viewer first, so it receives the keyboard.

| Action | Mouse or key |
|---|---|
| Rotate | `Alt` + left drag |
| Pan | `Alt` + middle drag |
| Zoom | `Alt` + right drag, or mouse wheel |
| Select a camera, or a survey point on a mesh | `Ctrl` + click |
| Go to a camera, or center the view on a point of a mesh | `Ctrl` + `Shift` + click |
| Top, bottom view | Numpad `8`, `2` |
| Front, back view | Numpad `5`, `7` |
| Left, right view | Numpad `4`, `6` |
| Perspective or orthographic view | Numpad `.` |
| Fit the view to the scene | `K` |
| Reset the zoom | `Z` |

When you look through a camera, `Shift` + left drag pans the image and `Shift` + wheel zooms the image.

Click the **?** button at the top right of the viewer to see this list in Meshroom.

## Inspector

The inspector is on the right of the 3D Viewer.

```{image} /images/user-guide/inspector3d.png
:alt: Inspector of the 3D Viewer
```

The buttons at the top show or hide the grid, the axes and the bounding box.

### Camera Properties

The settings of the view: field of view (FOV), near and far planes, zoom.

### 3D Objects

The list of loaded objects, grouped by type: SfM data, meshes, depth maps.
Each row has buttons to:

- show or hide the object.
  `Ctrl` + click shows only this object.
- show its advanced settings
- **Fit Camera to Layer**: move the view to see the whole object
- **Pickable**: allow clicking on the object
- remove it from the viewer

The advanced settings depend on the object:

- **SfM data**: show the cameras, the points, the camera path; select a camera to **View Through Camera** and see its image on top of the scene.
- **Meshes**: the shading (Shaded, Normal, Material, PBR), the display (Solid, Solid + Wireframe, Wireframe) and the opacity.

## Bounding box

Some nodes, such as `Meshing`, can limit the reconstruction to a box.
When this option is on, the box appears in the 3D Viewer.

- Drag a handle to move, rotate or scale the box, or to move one face.
- Right-click a handle to reset the translation, rotation or scale.
