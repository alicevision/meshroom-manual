# Linux

Meshroom runs on Linux x86_64 distributions with glibc 2.35 or newer, for example Ubuntu 22.04, Debian 12 or Rocky Linux 9.

1. Download the Linux archive (`.tar.gz`) from the [releases page](https://github.com/alicevision/Meshroom/releases).
2. Extract it:

   ```bash
   tar -xzf Meshroom-<version>-linux.tar.gz
   ```

3. Start Meshroom from the extracted folder:

   ```bash
   cd Meshroom-<version>
   ./Meshroom
   ```

You can open a project or import images directly from the command line:

```bash
./Meshroom myProject.mg
./Meshroom --import /path/to/images --pipeline photogrammetry
./Meshroom --help
```

## Missing system libraries

Meshroom needs the usual X11 and OpenGL libraries of your system.
If Meshroom does not start and shows an error about the "Qt platform plugin", install them.
On Debian and Ubuntu:

```bash
sudo apt-get install libgl1 libegl1 libopengl0 libfontconfig1 libglib2.0-0 libdbus-1-3 \
  libxcb-cursor0 libxcb-xinerama0 libxcb-icccm4 libxcb-image0 libxcb-keysyms1 \
  libxcb-randr0 libxcb-render-util0 libxcb-shape0 libxkbcommon-x11-0
```

## Black or empty window

On some computers, the window stays black because the wrong OpenGL driver is used.
Make sure the NVIDIA driver is installed and used by your desktop session.

## Community packages

Some distributions have community packages of Meshroom, for example on the Arch User Repository (AUR).
They are not maintained by the Meshroom team and may be out of date.
