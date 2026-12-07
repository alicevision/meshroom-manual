# `meshroom_statistics`

Show the CPU, RAM and GPU used by the nodes of a project.
It is the same data as the **Statistics** tab of the {doc}`Node Editor </user-guide/node-editor>`.

```bash
meshroom_statistics /path/to/project.mg --graph Texturing_1 --exportHtml stats.html
```

| Option | What it does |
|---|---|
| `GRAPHFILE.mg` | The project. |
| `--node NODE` | Show only this node. |
| `--graph NODE` | Show this node and the nodes it needs. |
| `--exportHtml FILE` | Write the statistics as charts in an HTML file. |
| `-v`, `--verbose` | Level of the messages. |
