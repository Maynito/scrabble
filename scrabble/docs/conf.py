# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

import scrabble

import sys

sys.path.append('../scrabble')
sys.path.append('../scrabble/Model')
sys.path.append('../scrabble/View')
sys.path.append('../scrabble/Controller')

project = 'scrabble'
copyright = '2025, Bastien Prevot, Kenzo Farrugia, Lucas Autret, Maxime Terrien, Romain Wach, Theo Grandsart'
author = 'Bastien Prevot, Kenzo Farrugia, Lucas Autret, Maxime Terrien, Romain Wach, Theo Grandsart'
release = scrabble.__version__

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ["sphinx.ext.autodoc"]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinx_rtd_theme"
html_static_path = ['_static']
