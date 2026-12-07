# `meshroom_newNodeType`

Create a node description from a command line program.
It reads the help of the program and writes a Python file with one setting for each option.

```bash
meshroom_newNodeType MyNode /path/to/myProgram --output /path/to/myPlugin/meshroom/myNodes
```

| Option | What it does |
|---|---|
| `NODE_NAME` | Name of the new node. |
| `CMDLINE` | The program to wrap. |
| `--output DIR` | Folder where the node file is written. |
| `--parser` | How to read the help of the program: `boost`, `cmdLineLib` or `basic`. |
| `--force` | Overwrite the file if it exists. |

Check and complete the generated file.
See {doc}`/user-guide/nodes`.
