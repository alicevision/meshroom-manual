[![CC BY-SA 4.0](https://img.shields.io/badge/license-CC%20BY--SA%204.0-blue.svg?style=flat-square)](https://creativecommons.org/licenses/by-sa/4.0/)
[![language: MyST Markdown](https://img.shields.io/badge/language-MyST%20Markdown-black.svg?style=flat-square)](https://myst-parser.readthedocs.io/)

# Meshroom Manual

User manual for [Meshroom](https://github.com/alicevision/Meshroom).

- Read it online: https://meshroom-manual.readthedocs.io/en/latest/
- Download the PDF: https://readthedocs.org/projects/meshroom-manual/downloads/

The manual is being reworked for Meshroom 2026: some pages still describe older versions.

## Build

Requires Python 3.11 or newer, and git (the first build downloads the node descriptions, see [Node reference](#node-reference)).

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
make html
```

Open `build/html/index.html` in a browser. Run `make html` again after each change and refresh the page.

The PDF is built by Read the Docs. To build it locally you also need a LaTeX installation with XeLaTeX and the GNU FreeFont fonts, then run `make latexpdf`.

## Test

Run the same check as the CI before opening a pull request:

```bash
make html SPHINXOPTS="-W --keep-going"
```

`-W` turns every warning into an error: broken links between pages, pages missing from the table of contents, invalid Markdown directives. The build must finish without any warning.

To also check external links (slower, needs network):

```bash
make linkcheck
```

## Node reference

The pages in `source/node-reference/` are generated at every build by the Sphinx extension `source/_ext/node_reference.py`, from the node descriptions in the [Meshroom](https://github.com/alicevision/Meshroom) and [AliceVision](https://github.com/alicevision/AliceVision) repositories. They are not committed.

- **Sources:** the repositories and commits are set in `node_reference_sources` in `source/conf.py`. Update both commits to the release tags when documenting a new Meshroom release.
- **Download:** the first build downloads the node descriptions (about 10 MB) into `build/node-sources/`. Later builds reuse them.
- **Local checkouts:** to build from your own Meshroom or AliceVision checkout instead (for example to document unreleased changes), set `MESHROOM_SRC` and/or `ALICEVISION_SRC`:
  ```bash
  MESHROOM_SRC=../Meshroom ALICEVISION_SRC=../AliceVision make html
  ```
- **Clean up:** `make clean` deletes the build folder and the generated pages, leaving only `notes/` in `source/node-reference/`.
- **Hand-written notes:** add `source/node-reference/notes/<NodeName>.md`. It is included at the end of that node's page.

## Changelog

`source/references/changelog.md` lists the pull requests merged in Meshroom and AliceVision since the previous release, with a link to each one.
It is written by `scripts/changelog.py` from local clones of both repositories, and committed:

```bash
python scripts/changelog.py --meshroom ../Meshroom --alicevision ../AliceVision
```

Run it again before a release, with `--meshroom-from` and `--alicevision-from` set to the tags of the previous release (see `--help`).
The pull requests are sorted into groups from keywords of their titles: check the groups and move a line by hand if needed.

## Repository layout

| Path | Content |
|---|---|
| `source/` | Manual pages (MyST Markdown), images and Sphinx configuration (`conf.py`) |
| `source/<section>/` | One folder per part of the manual (the menu is set in `source/index.md`): `getting-started/`, `user-guide/`, `developer-guide/`, `pipelines/`, `command-line/`, `rendering-farms/`, `capturing/`, `faq/`, `more/`, `references/`, `glossary/`, `about/` |
| `source/node-reference/` | Node reference, generated at build time (only the hand-written `notes/` are committed) |
| `source/_static/` | Logo, animated banner, custom CSS and the image zoom script for the HTML theme |
| `source/_ext/` | Sphinx extension generating the node reference |
| `scripts/` | `changelog.py`, which writes the changelog page |
| `.github/workflows/` | CI: builds the manual on every pull request |
| `.readthedocs.yaml` | Read the Docs build (HTML and PDF) |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md), and [AGENTS.md](AGENTS.md) for commit rules. Open an issue for questions.

We could use some help with:
- checking grammar and spelling, fixing typos
- updating pages and screenshots for Meshroom 2026

## Versions

Tags follow the Meshroom release they document, for example `v2026.1`.
