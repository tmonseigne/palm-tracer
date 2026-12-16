"""Définit le groupe de paramètres d'affichage des graphiques."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import cast

from qtpy.QtWidgets import QGridLayout, QLabel, QSpinBox

from palm_tracer.Settings.Groups.BaseSettingGroup import BaseSettingGroup
from palm_tracer.Settings.Groups.BaseUIGroup import BaseUIGroup
from palm_tracer.Settings.Types import BaseSettingType, CheckBox, SpinInt
from palm_tracer.Tools import Ui


# --------------------------------------------------
@dataclass
class GraphDisplay(BaseSettingGroup):
	"""
	Regroupe les options de rendu statistique des graphiques.

	Paramètres regroupés :

	- ``Limits`` (:class:`~palm_tracer.Settings.Types.CheckBox.CheckBox`) : limite l'affichage à l'intervalle :math:`[\\mu-3\\sigma,\\mu+3\\sigma]`.
	- ``Sigma`` (:class:`~palm_tracer.Settings.Types.CheckBox.CheckBox`) : affiche les repères à un, deux et trois écarts-types de la moyenne.
	- ``Gauss``, ``Gauss Mix``, ``Poiss`` et ``Exp`` (:class:`~palm_tracer.Settings.Types.CheckBox.CheckBox`) : superposent respectivement les modèles
	  gaussien, mélange de deux gaussiennes, poissonnien et exponentiel.
	- ``KDE`` (:class:`~palm_tracer.Settings.Types.CheckBox.CheckBox`) : affiche l'estimation de densité par noyau.
	- ``Cumul`` (:class:`~palm_tracer.Settings.Types.CheckBox.CheckBox`) : produit un histogramme cumulatif.
	- ``Log Scale`` (:class:`~palm_tracer.Settings.Types.CheckBox.CheckBox`) : utilise une échelle logarithmique.
	- ``Count`` (:class:`~palm_tracer.Settings.Types.CheckBox.CheckBox`) : exprime l'axe Y en effectifs plutôt qu'en densité.
	- ``Bins`` (:class:`~palm_tracer.Settings.Types.SpinInt.SpinInt`) : nombre de classes de l'histogramme.
	  ``-1`` impose des classes de largeur 1 pour les données entières et ``0`` sélectionne automatiquement le nombre de classes.
	"""

	label: str = "Display"
	"""Libellé du groupe affiché dans l'interface."""
	_settings: dict[str, BaseSettingGroup | BaseSettingType] = field(init=False, default_factory=lambda: {
			"Limits":    CheckBox("Apply Limits", "Limits data to ±3σ around the mean (3-sigma rule).", True),
			"Sigma":     CheckBox("Show σ", "Plots dotted lines at distances of 1, 2, and 3 sigma from the mean."),
			"Gauss":     CheckBox("Show Gaussian", "Displays the Gaussian curve associated with the mean and standard deviation of the data."),
			"Gauss Mix": CheckBox("Show Gaussian Mixture", "Displays a fitted mixture of two Gaussian distributions."),
			"KDE":       CheckBox("Show KDE", "Displays the kernel density estimation (the curve closest to the histogram) associated with the data."),
			"Poiss":     CheckBox("Show Poisson", "Displays the Poissonnian curve associated with the mean of the data."),
			"Exp":       CheckBox("Show Exponential", "Displays the Exponential inverse curve associated with the mean of the data."),
			"Cumul":     CheckBox("Cumulative Histogram", "Show cumulative histogram instead of simple histogram."),
			"Log Scale": CheckBox("Log Scale", "Apply a logarithmic scale to the data."),
			"Count":     CheckBox("Count", "The data on Y is expressed in terms of count (instead of density.", True),
			"Bins":      SpinInt("Bins", "Use -1 for bins of width 1 on integer data, 0 for automatic binning, or a positive number to set the bin count.",
								 200, [-1, 1000])
			})
	"""Paramètres du groupe, créés indépendamment pour chaque instance."""
	_mode: int = field(init=False, default=1)
	"""Mode d'affichage du groupe dans l'interface."""

	# --------------------------------------------------
	def _populate_ui(self, ui: BaseUIGroup, name: str):
		"""
		Dispose les paramètres sur deux colonnes, avec le contrôle avant son libellé.

		:param ui: Interface du groupe à remplir.
		:param name: Nom de la vue des paramètres.
		"""
		grid = QGridLayout()
		Ui.init_layout(grid, margin=0)
		for index, setting in enumerate(self._settings.values()):
			option = cast(BaseSettingType, setting).get_ui(name)
			if isinstance(setting, SpinInt):
				box = cast(QSpinBox, option.boxes[0])
				Ui.set_spin_buttons(box, False)
				Ui.set_spin_width(box, n_char=4)
			option.layout.setSpacing(Ui.COMMON_SPACE)
			option.layout.insertWidget(1, cast(QLabel, option.label))
			grid.addLayout(option.layout, index // 2, index % 2)
		grid.setColumnStretch(0, 1)
		grid.setColumnStretch(1, 1)
		ui.body_layout.addRow(grid)


# --------------------------------------------------
if __name__ == "__main__":
	import sys

	from qtpy.QtWidgets import QApplication, QVBoxLayout, QWidget

	app = QApplication(sys.argv)
	w = QWidget()
	lay = QVBoxLayout(w)  # Crée et affecte la mise en page au widget
	group = GraphDisplay()
	lay.addWidget(group.get_ui().widget)
	lay.addStretch(1)
	w.show()
	sys.exit(app.exec_())
