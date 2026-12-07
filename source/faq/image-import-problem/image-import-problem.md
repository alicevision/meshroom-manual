# Images cannot be imported

## The images do not appear

- Check the format of your images, see {doc}`/user-guide/supported-formats`.
- Avoid special characters and non-ASCII characters in the paths of the images.
- On Windows, do not run Meshroom as administrator: drag and drop is disabled.
- Use **File > Import Images** instead of drag and drop.

## The images are corrupted

Some cameras, phones and drones write images with small errors.
Most image viewers ignore them, but AliceVision may fail to read them, with errors such as "extraneous bytes before marker" or "Missing EOI marker".

To fix them, convert the images again with an image tool, such as ImageMagick or IrfanView (batch conversion), with a quality of 100%.

## The camera is not recognized

The icon at the top left of each image in the {doc}`Image Gallery </user-guide/import-images>` shows if the camera is known.
If it is yellow, orange or red:

- Check that the images still have their metadata (EXIF).
  Some tools remove it when they edit or resize the images.
- Add your camera to the sensor database, see [Sensor database](/user-guide/import-images.md#sensor-database).

Meshroom can still reconstruct images with an unknown camera, but the result may be worse.
