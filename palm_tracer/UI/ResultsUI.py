"""Définit la représentation Qt des résultats de PALMTracer."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path

from qtpy.QtWidgets import QFormLayout, QGroupBox, QLabel, QPushButton, QStyle, QToolButton

from palm_tracer.Tools import Ui

_STATUS_TOOLTIPS = {
		"File":               "Current stack.",
		"Localizations":      "Localizations on the current stack.",
		"Beads":              "Beads on the current stack.",
		"Tracks":             "Tracking on the current stack.",
		"Tracks Reconnected": "Tracking after blinking reconnection on the current stack.",
		"MSD":                "Mean Square Displacement of tracks on the current stack.",
		"Instant D":          "Instant Diffusion of tracks on the current stack.",
		"Instant V":          "Net speed of tracks over each window.",
		"MSD Fit":            "Fit of tracks on the current stack.",
		}


# --------------------------------------------------
@dataclass
class ResultsUI:
	"""
	Représente une vue Qt des résultats de PALMTracer avec des boutons de suppression.

	La vue ne conserve aucune donnée métier. Elle affiche les statuts transmis par :class:`~palm_tracer.Results.Results`
	et peut ainsi être synchronisée avec les autres représentations du même modèle.

	:param title: Titre du groupe d'informations.
	:param space: Espacement interne entre les éléments, en pixels.
	:param margin: Marges internes du groupe, en pixels.
	"""

	title: str = "Information"
	"""Titre du groupe d'informations."""
	space: int = Ui.COMMON_SPACE
	"""Espacement entre les lignes, en pixels."""
	margin: int = Ui.COMMON_SPACE
	"""Marges internes du groupe, en pixels."""
	widget: QGroupBox = field(init=False)
	"""Widget contenant les informations sur les résultats."""
	layout: QFormLayout = field(init=False)
	"""Calque contenant les différentes lignes d'informations."""
	labels: dict[str, QLabel] = field(init=False, default_factory=dict)
	"""Libellés affichant les statuts des résultats."""
	clear_buttons: dict[str, QToolButton] = field(init=False, default_factory=dict)
	"""Corbeilles par catégorie."""
	open_folder_button: QPushButton = field(init=False)
	"""Bouton d'ouverture du dossier de résultats."""

	# --------------------------------------------------
	def __post_init__(self):
		"""Construit les composants Qt de la vue."""
		self.widget = QGroupBox(self.title)
		self.layout = Ui.make_form(self.widget, self.space, self.margin)
		self.layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)

		for key, tooltip in _STATUS_TOOLTIPS.items():
			label = QLabel("No" if key == "File" else "0")
			Ui.add_setting_row(self.layout, f"{key}: ", label, tooltip=tooltip, )
			self.labels[key] = label
			if key == "File": continue

			button = QToolButton(self.widget)
			button.setIcon(self.widget.style().standardIcon(QStyle.StandardPixmap.SP_DialogCancelButton))
			button.setToolTip(f"Clear {key.lower()} results.")
			button.setAccessibleName(f"Clear {key.lower()} results")
			self.clear_buttons[key] = button
			# Place la corbeille après l'espace extensible, à l'extrémité droite de la ligne.
			row = self.layout.itemAt(self.layout.rowCount() - 1, QFormLayout.ItemRole.FieldRole).layout()
			row.addWidget(button)

		self.open_folder_button = QPushButton("Open results folder", self.widget)
		self.open_folder_button.setEnabled(False)
		self.layout.addRow(self.open_folder_button)

	# ==================================================
	# region Mise à jour
	# ==================================================
	def update_status(self, status: Mapping[str, tuple[str, str]]):
		"""
		Actualise les statuts affichés.

		Les clés inconnues sont ignorées afin de permettre au modèle de fournir
		des informations qui ne sont pas représentées par cette vue.
		Les résultats affichent uniquement leurs compteurs. L'infobulle précise le type de résultat,
		la reconnexion éventuelle et les pourcentages conservés et retirés après filtrage.

		:param status: Couples (texte compact, infobulle) à afficher, indexés par type de résultat.
		"""
		for key, value in status.items():
			if key not in self.labels: continue
			text, tooltip = value
			self.labels[key].setText(text)
			self.labels[key].setToolTip(tooltip)

	# --------------------------------------------------
	def update_results_folder(self, path: Path | None):
		"""
		Actualise la disponibilité du bouton et son infobulle.

		:param path: Dossier des résultats, ou :obj:`None` si aucun dossier n'est associé.
		"""
		self.open_folder_button.setEnabled(path is not None and path.is_dir())
		self.open_folder_button.setToolTip(str(path) if path is not None else "")


# --------------------------------------------------
if __name__ == "__main__":
	import sys

	from qtpy.QtWidgets import QApplication, QVBoxLayout, QWidget

	app = QApplication(sys.argv)
	w = QWidget()
	lay = QVBoxLayout(w)  # Crée et affecte la mise en page au widget
	ui = ResultsUI()
	lay.addWidget(ui.widget)
	lay.addStretch(1)
	w.show()
	sys.exit(app.exec_())
