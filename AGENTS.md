# AGENTS.md

Guidance for AI coding agents (and humans) working on this repository.

## What this repository is

The user manual of [Meshroom](https://github.com/alicevision/Meshroom), published on Read the Docs as HTML and PDF.

- Pages are [MyST Markdown](https://myst-parser.readthedocs.io/) in `source/`, built with Sphinx and the Furo theme.
- `source/conf.py` holds the Sphinx configuration, including the documented Meshroom version (`release`).
- `source/node-reference/*.md` is generated at every build by the Sphinx extension `source/_ext/node_reference.py`, from the Meshroom and AliceVision commits set in `node_reference_sources` in `conf.py`. These pages are git-ignored: never edit or commit them. Change the extension, or the hand-written notes in `source/node-reference/notes/<Node>.md`.
- `source/references/changelog.md` is written by `scripts/changelog.py` from the git history of Meshroom and AliceVision, then committed. Regenerate it rather than editing the list by hand, except to move a misgrouped line.
- The manual is being reworked for Meshroom 2026. Some pages still describe older versions.

## Build and test

```bash
pip install -r requirements.txt
make html SPHINXOPTS="-W --keep-going"
```

The build must finish without any warning: CI fails on warnings. Run it before every commit that touches `source/` or `requirements.txt`.
The first build needs network access to download the node descriptions; see the README for using local checkouts instead.

## Commits

- One logical change per commit. Each commit must build without warnings on its own.
- Never commit generated files (node reference pages, `build/`).
- Message: a short imperative title (under 70 characters), a blank line, then a few plain sentences or bullets saying what changed and why. No jargon, no filler.
- Do not mix unrelated changes (a typo fix and a restructuring go in separate commits).

## Writing code and docs

- Keep code clear and readable for a human reviewer: simple functions, descriptive names, a short comment only where the reason is not obvious.
- Prefer the smallest change that fully solves the problem. Do not add dependencies, options or abstractions that are not needed.
- Pin exact versions in `requirements.txt` files.
- Write pages in MyST Markdown, one sentence per line (see CONTRIBUTING.md for conventions).
- Moving or renaming a page changes its URL: add the old path to `redirects` in `source/conf.py`.

## Keep files up to date

When a change affects how the repository is built, tested, structured or contributed to, update in the same commit:

- `README.md`: build, test, node reference, changelog and repository layout sections
- `CONTRIBUTING.md`: writing conventions and pull request checks
- `AGENTS.md`: this file
- `.github/workflows/` and `.readthedocs.yaml`: when build steps or requirements change
