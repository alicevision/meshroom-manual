# Attributes

Attributes are the settings of a node.
They are listed in its `inputs` and `outputs`, and shown in the {doc}`Node Editor </user-guide/node-editor>`.
All the types are in `meshroom.core.desc`.

| Type | Value |
|---|---|
| [`File`](#file) | A file or folder path |
| [`BoolParam`](#boolparam) | True or false |
| [`IntParam`](#intparam) | An integer |
| [`FloatParam`](#floatparam) | A decimal number |
| [`StringParam`](#stringparam) | A text |
| [`ChoiceParam`](#choiceparam) | One or several values from a list |
| [`ColorParam`](#colorparam) | A color |
| [`PushButtonParam`](#pushbuttonparam) | A button, no value |
| [`ListAttribute`](#listattribute) | A list of attributes of the same type |
| [`GroupAttribute`](#groupattribute) | A group of different attributes |
| [`AnySet`](#anyset) | A group the user can edit |
| [`Flow`](#flow) | A connection with no value |
| [`Size2d`, `Vec2d`](#size2d-and-vec2d) | Two numbers |
| [Shapes](#shapes) | Points, lines, rectangles, circles drawn on the images |

## Common options

All the attributes accept these options:

| Option | Meaning | Default |
|---|---|---|
| `name` | Name used in the code and in the command line: `node.myName.value`. | Required |
| `label` | Name shown in the Node Editor. | Built from `name` |
| `description` | Tooltip in the Node Editor. Explain what the attribute does. | `""` |
| `value` | Default value. See [Values and expressions](#values-and-expressions). | Depends on the type |
| `advanced` | Hide the attribute unless the user shows the advanced attributes. | `False` |
| `enabled` | Enable or disable the attribute. Can be a function of the node: `enabled=lambda node: node.useMask.value`. | `True` |
| `visible` | Show the attribute in the Node Editor. | `True` |
| `exposed` | Show the attribute as a pin in the Graph Editor. | `True` for `File`, `False` for the others |
| `invalidate` | Whether a change of the value changes the {doc}`unique id </user-guide/nodes>` of the node. Set it to `False` for attributes that do not change the result, such as a log level. | `True` |
| `commandLineGroup` | Group used by `{allParams}` in a {doc}`command line node <node-types>`. `""` leaves the attribute out of the command line. | `"allParams"` |
| `semantic` | How the interface shows the value, see [Semantics](#semantics). | `""` |
| `validators` | Checks of the value, see [Validators](#validators). | None |

`IntParam`, `FloatParam`, `BoolParam` and the shapes also accept `keyable=True` and `keyType`, to have a different value for each key, for example for each image (`keyType="viewId"`).

## Basic types

### File

A file or folder path.
File inputs and outputs are pins in the Graph Editor: connect them to pass files from node to node.

```python
desc.File(name="input", label="SfMData", description="Input scene.", value="")
desc.File(name="output", label="Mesh", description="Output mesh.", value="{nodeCacheFolder}/mesh.obj")
```

Outputs are usually paths in the cache folder of the node, with `{nodeCacheFolder}`.

### BoolParam

True or false, shown as a checkbox.

```python
desc.BoolParam(name="useGpu", label="Use GPU", description="", value=True)
```

### IntParam

An integer, shown as a slider and a field.

```python
desc.IntParam(name="maxFeatures", label="Max Features", description="", value=10000, range=(0, 100000, 100))
```

- `range=(min, max, step)` sets the slider.
  The user can still type a value outside of it.
- `autoValue` is a special value outside the range, for example `0` for "automatic" or "no limit".
  A button next to the field sets it.
  `autoLabel` and `autoIcon` change the text and the icon of this button.

```python
desc.IntParam(name="threads", label="Threads", description="0: use all the cores.", value=0,
              range=(1, 64, 1), autoValue=0, autoLabel="All cores")
```

### FloatParam

A decimal number.
Same options as `IntParam`.

```python
desc.FloatParam(name="threshold", label="Threshold", description="", value=0.5, range=(0.0, 1.0, 0.01))
```

### StringParam

A text.

```python
desc.StringParam(name="prompt", label="Prompt", description="What to look for.", value="person")
```

Use `semantic="multiline"` for a long text.

### ChoiceParam

A value from a list, shown as a drop-down list.

```python
desc.ChoiceParam(name="method", label="Method", description="", value="fast", values=["fast", "accurate"])
```

- With `exclusive=False`, the user can choose several values, and the value is a list.
- The list of values can be changed at run time, for example from a callback.
  Set `saveValuesOverride=True` to save the changed list in the project.

### ColorParam

A color, as a string such as `"#ff0000"`, shown with a color picker.

```python
desc.ColorParam(name="background", label="Background", description="", value="#000000")
```

### PushButtonParam

A button in the Node Editor, with no value.
When the user clicks it, Meshroom calls the `on<Name>Clicked` method of the node, see {doc}`computation`.

```python
desc.PushButtonParam(name="detect", label="Detect", description="Detect the spheres now.")
```

## Containers

### ListAttribute

A list of attributes of the same type.
The user can add and remove elements.

```python
desc.ListAttribute(
    name="inputs",
    label="Inputs",
    description="Files to merge.",
    elementDesc=desc.File(name="input", label="Input", description="", value=""),
    joinChar=" ",
)
```

- `elementDesc` describes one element.
- `joinChar` joins the elements on the command line.
- In the code, `node.inputs.value` is a list of attributes: use `[a.value for a in node.inputs.value]`.

### GroupAttribute

A group of attributes of different types, shown as a group the user can fold.

```python
desc.GroupAttribute(
    name="boundingBox",
    label="Bounding Box",
    description="",
    items=[
        desc.FloatParam(name="x", label="X", description="", value=0.0),
        desc.FloatParam(name="y", label="Y", description="", value=0.0),
    ],
    joinChar=",",
)
```

- `items` lists the attributes of the group.
- In the code, use `node.boundingBox.x.value`.
- A `ListAttribute` of `GroupAttribute` can be shown as a table in the Node Editor.

### AnySet

A group of attributes that the user can build in the Node Editor: add, remove and name attributes of any type.
Use it for custom parameters, for example the inputs and outputs of the `GraphInput` and `GraphOutput` nodes.

```python
desc.AnySet(name="custom", label="Custom Attributes", description="")
```

### Flow

A connection with no value.
Connect two `Flow` attributes to make a node wait for another one, when they share no file.

```python
desc.Flow(name="after", label="After", description="Compute after this node.")
```

## Geometry

### Size2d and Vec2d

Groups of two `FloatParam`: `width` and `height`, or `x` and `y`.

```python
desc.Size2d(name="size", label="Size", description="", width=1920, height=1080)
desc.Vec2d(name="offset", label="Offset", description="", x=0.0, y=0.0)
```

### Shapes

Shapes are drawn and edited on the images of the {doc}`Image Viewer </user-guide/2dviewer>`.
They are usually `keyable`, to have a different shape on each image.

| Type | Shape |
|---|---|
| `Point2d` | A point |
| `Line2d` | A line between two points |
| `Rectangle` | A rectangle |
| `Circle` | A circle |
| `SurveyPoint` | A 3D point with its 2D position in the image |
| `ShapeList` | A list of shapes of one type |

```python
desc.ShapeList(
    name="spheres",
    label="Spheres",
    description="One circle per sphere.",
    shape=desc.Circle(name="sphere", label="Sphere", description="", keyable=True, keyType="viewId"),
)
```

## Values and expressions

The default `value` can be:

- a fixed value: `value=10`
- an expression, with names in braces: `value="{nodeCacheFolder}/mesh.obj"`.
  The names are the same as in the {doc}`command line <node-types>`: `{nodeCacheFolder}`, `{uid}`, `{nodeType}`, and `{nameValue}` for the other attributes.
- a function of the node, for an output: `value=lambda attr: ...`
- `None`, for a **dynamic output**: its value is set during the computation, for example `node.count.value = 42`.
  It is available to the next nodes once the node is computed.

## Semantics

`semantic` tells the interface how to show a value:

| Semantic | Effect |
|---|---|
| `"image"` | The file is an image: it can be shown in the Image Viewer. |
| `"sequence"` | The file is an image sequence, played with the Sequence Player. |
| `"3d"` | The file can be shown in the 3D Viewer. |
| `"textFile"` | The file can be shown in the Text Viewer. |
| `"imageList"` | The value is a list of images. |
| `"multiline"` | The text is edited in a large text field. |
| `"shapeFile"` | The file holds shapes, shown in the Image Viewer. |
| `"color/hue"` | The number is a hue, edited with a color slider. |

## Validators

Validators check the value of an attribute.
When a check fails, the node shows a warning icon in the Graph Editor, and Meshroom asks for confirmation before submitting it.

```python
from meshroom.core.desc.validators import NotEmptyValidator, RangeValidator

desc.File(name="input", label="Input", description="", value="", validators=[NotEmptyValidator()])
desc.IntParam(name="count", label="Count", description="", value=5, validators=[RangeValidator(1, 10)])
```
