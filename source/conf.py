# Sphinx configuration for the Meshroom manual.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / '_ext'))

project = 'Meshroom'
author = 'Meshroom Contributors'
copyright = '2018-2026, Meshroom Contributors. This work is licensed under a CC-BY-SA 4.0 International license.'

# Single source for the documented Meshroom release.
release = '2026.1'
version = release

root_doc = 'index'

extensions = [
    'myst_parser',
    'sphinx.ext.autosectionlabel',
    'sphinxcontrib.bibtex',
    'sphinx_copybutton',
    'sphinx_design',
    'node_reference',
]

# Repositories and commits the node reference is generated from (see _ext/node_reference.py).
# Update both commits to the release tags when documenting a new Meshroom release.
node_reference_sources = {
    'meshroom': ('https://github.com/alicevision/Meshroom.git', 'cb981eaa1f70234d216b8692e74d3e528d3e2bfd'),
    'alicevision': ('https://github.com/alicevision/AliceVision.git', '659b330303b6a19b64760486b1329d5423029fba'),
}

# Section labels are '<doc path>:<title>' so identical titles on different pages don't clash.
autosectionlabel_prefix_document = True

source_suffix = {'.rst': 'restructuredtext', '.md': 'markdown'}
myst_enable_extensions = ['colon_fence', 'deflist', 'substitution']
bibtex_bibfiles = ['refs.bib']
# Node notes are included into generated node pages, not standalone pages.
exclude_patterns = ['_build', '.claude', 'feature-documentation/nodes/notes']

# -- HTML ---------------------------------------------------------------------
html_theme = 'furo'
html_title = f'Meshroom {release} Manual'
html_logo = '_static/meshroom.svg'
html_favicon = '_static/meshroom.svg'
html_static_path = ['_static']
html_css_files = ['custom.css']
html_theme_options = {
    # Meshroom brand blues, from meshroom/ui/img/meshroom.svg.
    'light_css_variables': {
        'color-brand-primary': '#0071bc',
        'color-brand-content': '#0071bc',
    },
    'dark_css_variables': {
        'color-brand-primary': '#3dbff6',
        'color-brand-content': '#3dbff6',
    },
    'source_repository': 'https://github.com/alicevision/meshroom-manual/',
    'source_branch': 'develop',
    'source_directory': 'source/',
    'footer_icons': [{
        'name': 'GitHub',
        'url': 'https://github.com/alicevision/Meshroom',
        'html': '<svg fill="currentColor" viewBox="0 0 16 16" height="1em" width="1em"><path fill-rule="evenodd" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"></path></svg>',
        'class': '',
    }],
}

# -- LaTeX / PDF --------------------------------------------------------------
latex_elements = {
    'fontpkg': r'\usepackage{lmodern}',
    'preamble': r'''
\newcommand\sphinxbackoftitlepage{%
\vspace*{\fill}
\begin{center}
''' + '© ' + copyright + r''' \\
Revision: ''' + release + r''' \\
\url{https://alicevision.org}
\end{center}
\vspace*{\fill}
}
''',
}
latex_show_urls = 'footnote'
