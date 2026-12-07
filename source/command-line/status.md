# `meshroom_status`

Show the state of the nodes of a project, for example to check a computation from a script.

```bash
meshroom_status /path/to/project.mg
meshroom_status /path/to/project.mg --node Meshing_1
```

| Option | What it does |
|---|---|
| `GRAPHFILE.mg` | The project. |
| `--node NODE` | Show only this node. |
| `--toNode NODE` | Show this node and the nodes it needs. |
| `-v`, `--verbose` | Level of the messages. |
