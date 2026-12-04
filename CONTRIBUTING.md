# How to contribute

- pages are written in [MyST Markdown](https://myst-parser.readthedocs.io/) (Markdown with Sphinx directives) and built with Sphinx
- do not make any changes to the general structure (yet)
- open an Issue for questions

# Common conventions

- write one sentence per line of your editor.
  This helps versioning the code and checking the differences.

- one `#` title per page, then nest sections in order:

  ```md
  # First

  ## Second

  ### Third

  #### Fourth
  ```

- use Sphinx directives with colon fences, e.g. `:::{note}` ... `:::`
- link to other pages with `{doc}` and a path from `source/`, e.g. ``{doc}`/faq/faq` ``
