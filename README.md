[![CC BY-SA 4.0](https://img.shields.io/badge/license-CC%20BY--SA%204.0-blue.svg?style=flat-square)](https://creativecommons.org/licenses/by-sa/4.0/)
[![language: MyST Markdown](https://img.shields.io/badge/language-MyST%20Markdown-black.svg?style=flat-square)](https://myst-parser.readthedocs.io/)

# About

Read the latest version on https://meshroom-manual.readthedocs.io/en/latest/ 
download the PDF from https://readthedocs.org/projects/meshroom-manual/downloads/

**This is documentation is work in progress.**

See [Project ToDo](https://github.com/alicevision/meshroom-manual/projects) for details.

# How to contribute

-   pages are written in [MyST Markdown](https://myst-parser.readthedocs.io/) (Markdown with Sphinx directives) and built with Sphinx
-   do not make any changes to the general structure (yet)
-   open an Issue for questions

We could use some help with:
- optimizing the formatting for pdf&html
- checking grammar and spelling, fixing typos
- anything listed here https://github.com/alicevision/meshroom-manual/projects

# How to Build

- install Python 3
- install the requirements:
```bash
pip install -r requirements.txt
```
- from the `meshroom-manual` directory, run `make html`, then open `build/html/index.html`

The PDF is built by Read the Docs (it needs a LaTeX install locally: `make latexpdf`).

# FAQ

**How to edit and preview MyST Markdown?**

-   [Visual Studio Code](https://code.visualstudio.com) with the [MyST-Markdown](https://marketplace.visualstudio.com/items?itemName=ExecutableBookProject.myst-highlight) extension
-   or run `make html` and refresh the page in your browser

**Release versions**

Format: v00.00.000

Example: v19.02.001 doc for Meshroom 2019.2, update 001
