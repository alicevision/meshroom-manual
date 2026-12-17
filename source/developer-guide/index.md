# Developer Guide

Meshroom is a node editor: you can extend it with your own nodes, pipelines, menus and render farm submitters, packaged as plugins.
This guide is for developers and technical directors who want to do that.

| Page | Content |
|---|---|
| {doc}`writing-nodes` | Create a plugin with one node, step by step. |
| {doc}`create-plugin` | Plugin folder, metadata, dependencies, environment and templates. |
| {doc}`node-types` | The base classes and mixins of nodes, and when to use each one. |
| {doc}`attributes` | All the attribute types and their options. |
| {doc}`computation` | Chunks, resources, callbacks and versions. |
| {doc}`menus` | Add menus to the menu bar of Meshroom. |
| {doc}`environment-variables` | All the environment variables of Meshroom and AliceVision. |
| {doc}`/rendering-farms/submitters` | Write a render farm submitter. |

To install and use plugins, see {doc}`/user-guide/plugins`.

```{toctree}
:maxdepth: 2

writing-nodes
create-plugin
node-types
attributes
computation
menus
environment-variables
```
