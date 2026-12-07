# `meshroom_submit`

Send a project to a render farm.

```bash
meshroom_submit /path/to/project.mg --submitter LocalFarm
```

| Option | What it does |
|---|---|
| `MESHROOMFILE.mg` | The project to send. |
| `--toNode NODE` | Send only this node and the nodes it needs. |
| `--submitter` | Name of the submitter to use. By default, the one set in `MESHROOM_DEFAULT_SUBMITTER`. |
| `--submitLabel` | Name of the job on the render farm. |

See {doc}`/rendering-farms/submitters`.
