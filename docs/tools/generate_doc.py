"""Construit la documentation bilingue de PALM Tracer en local ou en CI."""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

from generate_api_files import generate_api_rst
from generate_class_diagrams import generate_class_diagrams
from generate_test_reports_toc import generate_toctree_rst
from pytest_json_to_rst import generate_rst_from_json

ROOT_PATH = Path(__file__).resolve().parents[2]
DOCS_PATH = ROOT_PATH / "docs"
BUILD_PATH = DOCS_PATH / "_build"


# --------------------------------------------------
def main():
	"""
	Génère les sources Sphinx et construit la documentation en français et en anglais.

	En local, actualise les rapports disponibles et les catalogues de traduction anglais.
	En CI, construit le site à partir des rapports déposés par le workflow.
	"""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--ci", action="store_true", help="Utilise les rapports déjà déposés dans docs/reports et conserve les catalogues PO.")
	args = parser.parse_args()
	if shutil.which("dot") is None: parser.exit(1, "La commande 'dot' est introuvable. Installez Graphviz et ajoutez-le au PATH.\n")

	generate_class_diagrams()
	generate_api_rst()
	if not args.ci:
		reports_path, destination = ROOT_PATH / "reports", DOCS_PATH / "reports"
		if (reports_path / "test_report.json").is_file(): generate_rst_from_json(reports_path / "test_report.json", destination / "test_report.rst")
		if (reports_path / "monitoring.html").is_file():
			destination.mkdir(parents=True, exist_ok=True)
			shutil.copyfile(reports_path / "monitoring.html", destination / "monitoring.html")
	generate_toctree_rst()

	html_path = BUILD_PATH / "html"
	commands: list[list[str | Path]] = [
			["sphinx", "-b", "html", "-D", "language=fr", DOCS_PATH, html_path],
			["sphinx", "-b", "html", "-D", "language=en", DOCS_PATH, html_path / "en"]]
	if not args.ci:
		gettext_path = BUILD_PATH / "gettext"
		commands.extend([
				["sphinx", "-b", "gettext", DOCS_PATH, gettext_path],
				["sphinx_intl", "update", "-p", gettext_path, "-d", DOCS_PATH / "locale", "-l", "en", "-w", "0"]])
	for command in commands: subprocess.run([sys.executable, "-m", *command], cwd=ROOT_PATH, check=True)


# --------------------------------------------------
if __name__ == "__main__":
	main()
