# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information
import sys
from pathlib import Path
import os
sys.path.append(Path(os.path.join(Path(os.getcwd()).parent, "HTMS_Amber")).as_posix())


project_root = Path(__file__).resolve().parent.parent.parent 
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))
    print(f"Sphinx DEBUG: Added project root '{project_root}' to sys.path.")
else:
    print(f"Sphinx DEBUG: Project root '{project_root}' already in sys.path.")

autodoc_mock_imports = ["modeller"]

project = 'HTMS in Amber'
copyright = '2025, COMB-Lab'
author = 'Fergus Place'
release = '0.1.2'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',  # For Google/NumPy style docstrings
    'sphinx.ext.viewcode', # To link to source code
    'sphinx.ext.autosummary', # For generating summary tables
    'myst_parser',
    'sphinx.ext.mathjax',
    'sphinx.ext.githubpages',
]
#mathjax_path = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"
#new for md as landing
source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}
master_doc = 'index'
myst_enable_extensions = [
    "amsmath",
    "dollarmath",
    "colon_fence",
    "linkify",
]
myst_heading_anchors = 3
mathjax3_config = {
    "tex": {
        "inlineMath": [["\\(", "\\)"], ["$", "$"]],
        "displayMath": [["\\[", "\\]"], ["$$", "$$"]],
        "processEscapes": True,
        "packages": {'[+]': ['ams', 'color', 'physics', 'cancel', 'extpfeil', 'mhchem', 'ams', 'braket', 'unicode']}, 
    },
}

templates_path = ['_templates']
#exclude_patterns = ['old_index.rst']
exclude_patterns = ['old_index.md', "old_index copy.rst"]

html_theme_options = {
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/COMB-Lab/High-Throughput-MMPBSA-Mutational-Scanning",
            "icon": "fa-brands fa-square-github",
            "type": "fontawesome",
        }
    ],
    
    # 2. Navbar & Header Layout
    "logo": {
        "text": "HTMS in Amber",
    },
    "navbar_align": "left",
    "header_links_before_dropdown": 2, 
    
    "show_nav_level": 1,
    "navigation_depth": 4,
    "collapse_navigation": False,
    "show_toc_level": 2, 
    

    "pygments_light_style": "tango",
    "pygments_dark_style": "monokai",
    
    "secondary_sidebar_items": ["page-toc"],

    "footer_start": ["copyright"],
    "footer_end": ["sphinx-version", "theme-version"],
}



html_sidebars = {
    #"modules/**": ["sidebar-nav-bs", "sourcelink"],
    "HTMS_Amber/**": ["sidebar-nav-bs", "sourcelink"],
    "**": ["sidebar-nav-bs"]
}

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_baseurl = 'https://comb-lab.github.io/High-Throughput-MMPBSA-Mutational-Scanning/getting_started.html'
#html_theme = 'alabaster' #old one
html_theme = "pydata_sphinx_theme" #testing it 
html_static_path = ['_static']
# html_css_files = [
#     'custom.css',
# ]
autosummary_generate = True