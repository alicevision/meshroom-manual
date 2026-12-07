# `meshroom_localfarm`

:::{note}
The local farm only works on Linux for now.
It may not be included in every Meshroom build.
:::

Start, stop and check the local farm.
The local farm runs the nodes in the background on this computer, like a small render farm.
See {doc}`/rendering-farms/submitters`.

```bash
meshroom_localfarm start
meshroom_localfarm status
meshroom_localfarm stop
```

| Command | What it does |
|---|---|
| `start` | Start the local farm. |
| `stop` | Stop the local farm. |
| `restart` | Restart the local farm. |
| `status` | Check if the local farm is running. |
| `fullinfo` | Show all the information on the local farm and its jobs. |

The `-r` (`--root`) option sets the folder of the local farm, where it writes its logs.
By default, it is `~/.local_farm`.
