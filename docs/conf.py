"""Configure la génération de la documentation avec Sphinx."""

from __future__ import annotations

# -- Gestion des fichiers à ajouter ------------------------------------------
import shutil
import sys
from pathlib import Path
from urllib.parse import urlsplit

from docutils import nodes
from sphinx.writers.html5 import HTML5Translator

# Ajout du chemin vers le dossier palm_tracer
root = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(root), str(root / "palm_tracer")]

# -- Project information -----------------------------------------------------

project = "PALM Tracer"
copyright = "2026, Thibaut Monseigne"
author = "Thibaut Monseigne"
language = "fr"

# -- General configuration ---------------------------------------------------

extensions = [
		"sphinx.ext.autodoc",
		"sphinx.ext.autosummary",
		"sphinx.ext.autosectionlabel",
		"sphinx.ext.intersphinx",
		"sphinx.ext.mathjax",
		"sphinx.ext.napoleon",
		"sphinx.ext.todo",
		"sphinx.ext.viewcode",
		"sphinx.ext.graphviz",
		"sphinx_copybutton",
		"sphinxcontrib.jquery",
		"sphinx_qt_documentation",
		"sphinx_design",
		]

autodoc_typehints = "both"
graphviz_output_format = "svg"

intersphinx_mapping = {
		"python":       ("https://docs.python.org/3", None),
		"numpy":        ("https://numpy.org/doc/stable", None),
		"pandas":       ("https://pandas.pydata.org/pandas-docs/stable", None),
		"scipy":        ("https://docs.scipy.org/doc/scipy/", None),
		"scikit-image": ("https://scikit-image.org/docs/stable/", None),
		"matplotlib":   ("https://matplotlib.org/stable/", None),
		"seaborn":      ("https://seaborn.pydata.org/", None),
		"pillow":       ("https://pillow.readthedocs.io/en/stable/", None),
		"psutil":       ("https://psutil.readthedocs.io/en/stable/", None),
		"pytest":       ("https://docs.pytest.org/en/latest/", None),
		"pytest-cov":   ("https://pytest-cov.readthedocs.io/en/latest/", None),
		"pytest-qt":    ("https://pytest-qt.readthedocs.io/en/latest/", None),
		"napari":       ("https://napari.org/stable/", None),
		"magicgui":     ("https://pyapp-kit.github.io/magicgui/", None),
		"sphinx":       ("https://www.sphinx-doc.org/en/master/", None),
		"plotly":       ("https://plotly.com/python-api-reference/", None),
		}

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# -- Options for HTML output -------------------------------------------------

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]
html_css_files = ["css/custom.css"]
html_js_files = [("scripts/image_comparison.js", {"defer": "defer"})]
html_favicon = "_static/favicon.ico"

# Autoriser l'inclusion de contenu HTML brut
html_context = {"allow_html_in_rst": True}

# -- Automatisation ----------------------------------------------------------

autosummary_generate = False  # .			Évite des arborescences trop profondes et des liens internes vers de nouvelles pages
autodoc_member_order = "bysource"  # .		Évite le tri alphabétique
add_module_names = False  # .				Évite le nom des modules parents au début des objets
toc_object_entries_show_parents = "hide"  # Évite le nom des modules parents au début des objets dans l'arborescence
todo_include_todos = True
python_use_unqualified_type_names = True  # Évite le nom des modules parents au début des objets

suppress_warnings = ["autosectionlabel.*"]

# -- Multilingue ----------------------------------------------------------
locale_dirs = ["locale/"]
gettext_compact = False

# Création des fichiers de références de texte pour la traduction
# sphinx-build -b gettext docs/ docs/_build/gettext
# Création des fichiers de traductions
# sphinx-intl update -p docs/_build/gettext -d docs/locale -l fr -l en
# Génération de la documentation avec les traductions
# sphinx-build -b html -D language=fr docs docs/_build/html
# sphinx-build -b html -D language=en docs docs/_build/html/en

# --------------------------------------------------
def copy_dir(src: str | Path, dst: str | Path):
	"""Copie récursivement un dossier source vers un dossier destination."""
	src, dst = Path(src), Path(dst)
	if not src.exists(): return  # .				 Copie les fichiers si le dossier source existe
	dst.mkdir(parents=True, exist_ok=True)  # .		 Crée le dossier de destination s'il n'existe pas
	shutil.copytree(src, dst, dirs_exist_ok=True)  # Copie récursivement les fichiers du dossier source vers le dossier de destination.


copy_dir(root / "docs" / "reports", root / "docs" / "_build" / "html" / "reports")
copy_dir(root / "docs" / "reports", root / "docs" / "_build" / "html" / "en" / "reports")

default_language_code = "fr"

languages = [("Français", "fr"), ("English", "en")]


# --------------------------------------------------
class ImageLinkHTMLTranslator(HTML5Translator):
	"""Ouvre les liens directs vers les images dans un nouvel onglet."""

	def visit_reference(self, node: nodes.Element) -> None:
		"""Définit la cible HTML des liens vers les fichiers image."""
		suffix = Path(urlsplit(node.get("refuri", "")).path).suffix.lower()
		if suffix in {".avif", ".bmp", ".gif", ".ico", ".jpeg", ".jpg", ".png", ".svg", ".webp"} and "target" not in node:
			node["target"] = "_blank"
			node.setdefault("rel", "noopener")
		super().visit_reference(node)

	def depart_reference(self, node: nodes.reference) -> None:
		"""Ajoute une invitation à ouvrir l'animation sous son aperçu."""
		if isinstance(node.parent, nodes.figure) and len(node) == 1 and isinstance(node[0], nodes.image):
			if Path(urlsplit(node.get("refuri", "")).path).suffix.lower() == ".gif":
				label = "Cliquez pour voir l’animation" if self.builder.config.language == "fr" else "Click to view the animation"
				self.body.append(f'<br><span class="animation-link-label">{self.encode(label)}</span>')
		super().depart_reference(node)


# --------------------------------------------------
def setup(app):
	"""Configure les liens d'images et ajoute le contexte de langue au rendu HTML."""

	app.set_translator("html", ImageLinkHTMLTranslator)

	# --------------------------------------------------
	def _inject_context(app_, pagename, template, context, doctree):
		"""
		Ajoute les informations de langue au contexte du gabarit.

		:param app_: Application Sphinx.
		:param pagename: Nom de la page générée.
		:param template: Nom du gabarit.
		:param context: Contexte transmis au gabarit.
		:param doctree: Arbre documentaire de la page.
		"""
		cur = app_.config.language or default_language_code
		context["default_language_code"] = default_language_code
		context["current_language_code"] = cur
		context["languages"] = languages

	app.connect("html-page-context", _inject_context)
