# Plugins

A plugin is a set of nodes, pipeline templates, menus and render farm submitters, with their own dependencies.
Meshroom only needs a `meshroom` folder: the rest of the plugin can have any structure.

## Folder structure

```text
myPlugin/                    plugin root folder
├── meshroom/                what Meshroom loads
│   ├── myNodes/             a set of nodes (a Python package)
│   │   ├── __init__.py
│   │   ├── NodeA.py
│   │   └── NodeB.py
│   ├── otherNodes/          another set of nodes
│   │   ├── __init__.py
│   │   └── NodeC.py
│   ├── menu.py              optional: menus of the plugin
│   ├── myTemplate1.mgt      pipeline templates
│   └── myTemplate2.mgt
├── pyproject.toml           optional: metadata, dependencies, environment
├── venv/                    optional: Python environment used to compute the nodes
└── ...                      your own code, any structure
```

- Each Python package in `meshroom/` is a set of nodes.
  Name each node file like its class, in UpperCamelCase: `NodeA.py` contains `class NodeA`.
- Each `.mgt` file in `meshroom/` is a pipeline template, shown on the home page.
- `menu.py` adds menus to the menu bar, see {doc}`menus`.
- Submitters are found in the same way as nodes, see {doc}`/rendering-farms/submitters`.

## Load a plugin

| Method | How |
|---|---|
| Plugin Manager | Install it from a registry, see {doc}`/user-guide/plugins`. |
| Plugins folder | Copy the plugin folder into the `plugins` folder next to the Meshroom executable. |
| Environment variable | Add the plugin root folder to `MESHROOM_PLUGINS_PATH`. |
| Rez | Add `name-version=/path/to/root` to `MESHROOM_REZ_PLUGINS`. |

Plugins loaded with `MESHROOM_USER_PLUGINS_PATH` or `MESHROOM_USER_REZ_PLUGINS` are **user plugins**: their nodes show a badge in the Graph Editor, to say they are not maintained by the Meshroom team.

See {doc}`environment-variables` for all the variables.

## Metadata: `pyproject.toml`

All the fields are optional.

```toml
[project]
name = "myPlugin"
version = "1.0.0"
description = "What the plugin does."
authors = [ {name = "Jane Doe"} ]
license = "MIT"
dependencies = ["numpy"]

[tool.meshroom]
publisher = "myStudio"
requirements = "NVIDIA GPU with 8 GB of memory"
env = [
    { key = "MY_VAR", type = "string", value = "myValue" },
    { key = "MY_MODELS", type = "path", value = "models" },
]

[[tool.meshroom.assets]]
name = "myWeights"
category = "model"
url = "https://example.com/path/to/weights.pt"
path = "models/weights.pt"
sha256 = "eefe175fb7c1c605de5c351ef12271f52663874ea3a01cae75f767201f1fe0c3"
```

| Field | Meaning |
|---|---|
| `name`, `version`, `description`, `authors`, `license` | Shown in the Plugin Manager. |
| `dependencies` | Python packages, installed in the `venv` of the plugin when it is installed with the Plugin Manager. |
| `publisher` | Who publishes the plugin. |
| `requirements` | What the plugin needs to run, for example a GPU. Only displayed. |
| `env` | Environment variables set when the nodes of the plugin are computed. A `path` value is relative to the plugin root folder. |
| `assets` | Files downloaded into the plugin folder when the plugin is installed or updated with the Plugin Manager, for example machine learning models. `sha256` is optional but recommended. |

:::{dropdown} Legacy `config.json`
Plugins without a `pyproject.toml` can use a `meshroom/config.json` file, either as a list of environment variables:

```json
[
    { "key": "MY_VAR", "type": "string", "value": "myValue" },
    { "key": "MY_PATH", "type": "path", "value": "relativeOrAbsolutePath" }
]
```

or as an object with `name`, `version`, `publisher`, `authors`, `description`, `requirements`, `env` and `assets` keys.
In `config.json`, a relative `path` is resolved from the `meshroom` folder, not from the plugin root folder.
:::

## Dependencies and environment

The nodes of a plugin run in the environment of the plugin:

- Python nodes (`desc.Node`) are always computed in a separate process.
  If the plugin has a `venv` folder, this process uses its Python interpreter and packages.
- The `env` variables of the metadata are set.
- For a Rez plugin, the nodes run in the Rez environment of the package.

The Plugin Manager creates the `venv` and installs the `dependencies` for you.
For a plugin loaded from a folder, create it yourself:

```bash
cd myPlugin
python -m venv venv
venv/bin/pip install numpy
```

:::{note}
The node descriptions (the `inputs`, `outputs` and other class attributes) are loaded by Meshroom itself.
Import heavy dependencies inside `process`, not at the top of the file, so that Meshroom can load the node even when they are not installed in its own environment.
:::

## Templates

To add pipelines to your plugin, save them as templates in its `meshroom` folder.

1. Build the graph in Meshroom.
2. Use **File > Templates > Save As Template...** and save it in the `meshroom` folder of your plugin.
3. Give it a label, a category, an icon and a description.

They are stored in the header of the `.mgt` file:

```json
{
    "header": {
        "template": true,
        "templateInfo": {
            "label": "Photogrammetry",
            "category": "3D Reconstruction",
            "icon": "photo_camera",
            "description": "Reconstruct a textured mesh from a set of images."
        }
    }
}
```

| Key | Meaning | Default |
|---|---|---|
| `label` | Name shown on the home page and in the menus. | The file name split on capitals: `panoramaHdr` gives "Panorama Hdr". |
| `category` | Group on the home page, and sub-menu in **File > New Pipeline** and in the node menu. The usual categories have a fixed color; other names get a color computed from the name. | `Other` |
| `icon` | Name of a [Material Icon](https://fonts.google.com/icons), for example `photo_camera`. | No icon |
| `description` | Tooltip on the home page. | None |

Projects created from a template keep its name and plugin, so changing the template information updates the existing projects on the home page.
Check a template with `meshroom_info pipelines -n myTemplate1`.

## Publish a plugin

To make your plugin installable from the Plugin Manager, add it to a registry:

- the public [meshroomHub registry](https://github.com/meshroomHub/pluginRegistry), or
- your own registry, a JSON file that users add with `meshroom_plugins registry add URL`.
