# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'MX Linux Users Manual'
copyright = '2025, MX Linux Inc.'
author = 'MX Linux Inc.'
release = '0.1'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ['_templates']
html_logo = "images/MX_LINUX_Logo.svg"
exclude_patterns = []
numfig = True


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'pydata_sphinx_theme'
html_static_path = ['_static']
# -- Option for theme pydata --#
html_sidebars = {
  "**": []
}
html_theme_options = {
   "use_edit_page_button": "True",

}

html_context = {
    "gitlab_user": "david-santana",
    "gitlab_repo": "mxlinux-doc",
    "gitlab_version": "main",
    "doc_path": "source",
}



