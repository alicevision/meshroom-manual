# Menus

A plugin can add its own menus to the menu bar of Meshroom, between **Process** and **Help**.
Use them to open a tool, change an option of your plugin or run an action on the current project.

## Add a menu

Create a `menu.py` file at the root of the `meshroom` folder of your plugin:

```text
myPlugin/
└── meshroom/
    ├── menu.py
    └── myNodes/
```

```python
# menu.py
from meshroom.ui.menu import Menu, MeshroomMenuManager


def showProject(menu, app, **kwargs):
    app.showMessage(f"Current project: {app.activeProject.graph.filepath}")


menu = Menu("My Plugin")
menu.addButton("showProject", label="Show Project Path", callback=showProject,
               tooltip="Show the path of the current project", shortcut="Ctrl+Alt+P")
MeshroomMenuManager.registerMenu(menu)
```

Meshroom runs this file when it loads the plugin.
One file can register several menus.
If the file has an error, Meshroom writes it in the log and starts without the menu.

:::{note}
Menus only exist in the interface: `meshroom_batch` and `meshroom_compute` ignore `menu.py`.
Only the `menu.py` at the root of the `meshroom` folder is used, not one in a sub-folder.
:::

## Menu entries

Create a menu with `Menu(name, icon=None, index=-1)`, then add entries to it:

| Method | What it adds |
|---|---|
| `addButton(name, callback, label, icon, tooltip, index, shortcut)` | An entry that runs an action. |
| `addCheckbox(name, callback, label, icon, tooltip, index, shortcut, checked)` | An option to turn on or off. `checked` is its first state, off by default. |
| `addRadioButton(name, items, callback, label, icon, index)` | A sub-menu to choose one item in a list. `items` is a list of `MenuItem(name, label)`. The first one is selected at the start. |
| `addSubmenu(name, icon, index)` | A sub-menu. Returns a `Menu`, to add entries to it. |
| `addSeparator(index)` | A line between two entries. |

Only `name`, `callback` and `items` are required.

| Argument | Meaning |
|---|---|
| `name` | Identifier of the entry. |
| `label` | Text of the entry. Default: the name. |
| `icon` | Path to an image file. |
| `tooltip` | Text shown when the mouse is over the entry. |
| `shortcut` | Keyboard shortcut, for example `"Ctrl+Alt+P"`. It works in the whole application: avoid the {doc}`shortcuts of Meshroom </user-guide/shortcuts>`. |
| `index` | Position in the menu. Default: at the end. |

- Two entries of the same menu cannot have the same name or the same label.
- Two menus of the menu bar cannot have the same name: the second one is ignored.
- Sub-menus, including radio buttons, can be nested up to 2 levels below a menu of the menu bar.
  Deeper ones are disabled.

```python
from meshroom.ui.menu import Menu, MenuItem, MeshroomMenuManager


def setPreview(menu, app, enabled, **kwargs):
    app.showMessage(f"Preview: {enabled}")


def setQuality(menu, app, selected, **kwargs):
    app.showMessage(f"Quality: {selected.name}")


menu = Menu("My Plugin")
menu.addCheckbox("preview", label="Show Preview", callback=setPreview, checked=True)
menu.addSeparator()
options = menu.addSubmenu("Options")
options.addRadioButton("quality", label="Quality", callback=setQuality,
                       items=[MenuItem("low", "Low"), MenuItem("high", "High")])
MeshroomMenuManager.registerMenu(menu)
```

## Callbacks

A callback is a function, or an object of a class that inherits from `MenuCallback` and defines `__call__`.
Meshroom calls it with:

| Argument | Meaning |
|---|---|
| `menu` | The `Menu` that contains the entry. |
| `app` | The Meshroom application. `app.activeProject` is the current project, and `app.showMessage(text)` shows a message in the status bar. |
| `enabled` | Checkboxes only: the new state. |
| `selected` | Radio buttons only: the selected `MenuItem`. |

## Extend the menu of another plugin

To add entries to a menu registered by another plugin, write a `MenuExtension` in your `menu.py`.
Set `parent` to the name of the menu, and add the entries in `register`:

```python
from meshroom.ui.menu import MenuExtension, MeshroomMenuManager


def sayHello(menu, app, **kwargs):
    app.showMessage("Hello")


class MyExtension(MenuExtension):
    parent = "My Plugin"

    def register(self):
        self.addButton("hello", label="Say Hello", callback=sayHello)


MeshroomMenuManager.registerMenuExtension(MyExtension())
```

If no plugin registers the parent menu, the extension is ignored with a message in the log.
The menus of Meshroom itself, such as **File** or **Edit**, cannot be extended.
