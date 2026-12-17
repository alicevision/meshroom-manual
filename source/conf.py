# Sphinx configuration for the Meshroom manual.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / '_ext'))

project = 'Meshroom'
author = 'Meshroom Contributors'
copyright = '2018-2026, Meshroom Contributors. This work is licensed under a CC-BY-SA 4.0 International license.'

# Single source for the documented Meshroom release.
# 'develop' until Meshroom 2026.1 is released; then set it to the release number.
release = 'develop'
version = release

root_doc = 'index'

extensions = [
    'myst_parser',
    'sphinx.ext.autosectionlabel',
    'sphinxcontrib.bibtex',
    'sphinx_copybutton',
    'sphinx_design',
    'node_reference',
    'sphinx_reredirects',
]

# Repositories and commits the node reference is generated from (see _ext/node_reference.py).
# Update both commits to the release tags when documenting a new Meshroom release.
node_reference_sources = {
    'meshroom': ('https://github.com/alicevision/Meshroom.git', 'b246f91ac02c8330d8b11c6c5888a60b3cd5cc75'),
    'alicevision': ('https://github.com/alicevision/AliceVision.git', '16d1f5db4ab07c61d7e320e2f80561bd80929a51'),
}

# Section labels are '<doc path>:<title>' so identical titles on different pages don't clash.
autosectionlabel_prefix_document = True

source_suffix = {'.rst': 'restructuredtext', '.md': 'markdown'}
myst_enable_extensions = ['colon_fence', 'deflist', 'substitution']
bibtex_bibfiles = ['refs.bib']
# Node notes are included into generated node pages, not standalone pages.
exclude_patterns = ['_build', '.claude', 'node-reference/notes']

# -- Redirects ----------------------------------------------------------------
# Old page URLs lead to their new page, so outside links to the manual keep working.
redirects = {
    'first-steps/install/requirements': '/getting-started/requirements.html',
    'first-steps/install/getting-meshroom/index': '/getting-started/install/index.html',
    'first-steps/install/getting-meshroom/platforms/windows': '/getting-started/install/windows.html',
    'first-steps/install/getting-meshroom/platforms/linux': '/getting-started/install/linux.html',
    'first-steps/install/getting-meshroom/platforms/osx': '/getting-started/install/osx.html',
    'first-steps/install/getting-meshroom/platforms/docker': '/getting-started/install/docker.html',
    'first-steps/install/getting-meshroom/platforms/google-colab': '/getting-started/install/index.html',
    'first-steps/test/index': '/getting-started/first-reconstruction.html',
    'first-steps/test/reconstruction-eval/reconstruction-eval': '/getting-started/first-reconstruction.html',
    'feature-documentation/gui/index': '/user-guide/index.html',
    'feature-documentation/gui/image-gallery/index': '/user-guide/import-images.html',
    'feature-documentation/gui/image-gallery/augment-reconstruction': '/user-guide/import-images.html',
    'feature-documentation/gui/image-gallery/live-reconstruction': '/user-guide/import-images.html',
    'feature-documentation/gui/start': '/user-guide/start.html',
    'feature-documentation/gui/graph-editor': '/user-guide/graph-editor.html',
    'feature-documentation/gui/2dviewer': '/user-guide/2dviewer.html',
    'feature-documentation/gui/3dviewer': '/user-guide/3dviewer.html',
    'feature-documentation/gui/import-old': '/user-guide/import-old.html',
    'feature-documentation/core/nodes': '/user-guide/nodes.html',
    'feature-documentation/core/supported-formats': '/user-guide/supported-formats.html',
    'feature-documentation/core/pipelines/index': '/pipelines/index.html',
    'feature-documentation/core/pipelines/photogrammetry': '/pipelines/photogrammetry.html',
    'feature-documentation/core/pipelines/hdr': '/pipelines/hdr.html',
    'tutorials/turntable/turntable': '/pipelines/object.html',
    'feature-documentation/cmd/index': '/command-line/index.html',
    'feature-documentation/cmd/photogrammetry': '/command-line/batch.html',
    'feature-documentation/cmd/compute': '/command-line/compute.html',
    'feature-documentation/cmd/submit': '/command-line/submit.html',
    'feature-documentation/cmd/status': '/command-line/status.html',
    'feature-documentation/cmd/statistics': '/command-line/statistics.html',
    'feature-documentation/cmd/newNodeType': '/command-line/newNodeType.html',
    'feature-documentation/core/submitters': '/rendering-farms/submitters.html',
    'tutorials/sketchfab/sketchfab': '/getting-started/first-reconstruction.html',
    'first-steps/install/index': '/getting-started/install/index.html',
    'first-steps/install/getting-meshroom/platforms/index': '/getting-started/install/index.html',
    'feature-documentation/core/index': '/user-guide/index.html',
    'tutorials/tutorials': '/more/more.html',
    # Pages of features removed from Meshroom.
    'user-guide/augment-reconstruction': '/user-guide/import-images.html',
    'user-guide/live-reconstruction': '/user-guide/import-images.html',
    # Outdated pages removed from the manual.
    'getting-started/install/google-colab': '/getting-started/install/index.html',
    'getting-started/reconstruction-eval/reconstruction-eval': '/getting-started/first-reconstruction.html',
    'more/sketchfab/sketchfab': '/getting-started/first-reconstruction.html',
    'pipelines/turntable': '/pipelines/object.html',
    # Developer pages moved to the Developer guide.
    'user-guide/writing-nodes': '/developer-guide/writing-nodes.html',
    'user-guide/environment-variables': '/developer-guide/environment-variables.html',
    # FAQ pages merged into Troubleshooting or into the user guide.
    'faq/needs-cuda/needs-cuda': '/faq/troubleshooting/troubleshooting.html',
    'faq/crashed-at-meshing/crashed-at-meshing': '/faq/troubleshooting/troubleshooting.html',
    'faq/depthmap-slow/depthmap-slow': '/faq/troubleshooting/troubleshooting.html',
    'faq/graph-external/graph-external': '/faq/troubleshooting/troubleshooting.html',
    'faq/supported-image-formats/supported-image-formats': '/user-guide/supported-formats.html',
}
# Node pages of the previous manual. Nodes removed since then lead to the node reference index.
OLD_NODE_PAGES = [
    'CameraInit', 'ConvertSfMFormat', 'DepthMap', 'DepthMapFilter', 'ExportAnimatedCamera',
    'ExportColoredPointCloud', 'ExportMatches', 'FeatureExtraction', 'FeatureMatching',
    'GlobalSfM', 'ImageMatching', 'ImageMatchingMultiSfM', 'ImageProcessing', 'KeyframeSelection',
    'LdrToHdrCalibration', 'LdrToHdrMerge', 'LdrToHdrSampling', 'MeshDecimate', 'MeshDenoising',
    'MeshFiltering', 'MeshResampling', 'Meshing', 'PanoramaCompositing', 'PanoramaEstimation',
    'PanoramaInit', 'PanoramaPrepareImages', 'PanoramaWarping', 'PrepareDenseScene',
    'SfMAlignment', 'SfMTransfer', 'SfMTransform', 'SketchfabUpload', 'StructureFromMotion',
    'Texturing',
]
REMOVED_NODE_PAGES = [
    'CameraCalibration', 'CameraDownscale', 'CameraLocalization', 'CameraRigCalibration',
    'CameraRigLocalization', 'ExportMaya', 'HDRIstitching', 'LDRToHDR', 'PanoramaExternalInfo',
    'Publish', 'index',
]
redirects.update({f'feature-documentation/nodes/{name}': f'/node-reference/{name}.html' for name in OLD_NODE_PAGES})
redirects.update({f'feature-documentation/nodes/{name}': '/node-reference/index.html' for name in REMOVED_NODE_PAGES})

# -- HTML ---------------------------------------------------------------------
html_theme = 'furo'
html_title = f'Meshroom {release} Manual'
html_logo = '_static/meshroom.svg'
html_favicon = '_static/meshroom.svg'
html_static_path = ['_static']
html_css_files = ['custom.css']
html_js_files = ['image-zoom.js']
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
# pdflatex stops on characters such as the ↳ of the node tables; xelatex and its FreeFont fonts print them.
latex_engine = 'xelatex'
latex_elements = {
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
