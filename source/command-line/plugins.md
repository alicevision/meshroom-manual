# `meshroom_plugins`

Install, update and remove plugins.
It does the same as the {doc}`Plugin Manager </user-guide/plugins>`.

```bash
meshroom_plugins list --available
meshroom_plugins install mrSegmentation
```

Restart Meshroom after a change.

| Command | What it does |
|---|---|
| `list [NAME] [--installed] [--available]` | List the plugins. |
| `search NAME [--installed] [--available]` | Search for plugins by name. |
| `info NAME ...` | Show the details of plugins. |
| `install NAME[=VERSION] ...` | Install plugins, for example `mrSegmentation` or `mrSegmentation=v1.6.0`. |
| `update NAME[=VERSION] ...` | Update plugins. |
| `remove NAME ...` | Remove plugins. |
| `registry list` | List the plugin registries. |
| `registry add URL` | Add a plugin registry. |
| `registry remove URL` | Remove a plugin registry. |

`install`, `update` and `remove` ask for confirmation.
Add `-f` (`--force`) to skip it, for example in a script.
