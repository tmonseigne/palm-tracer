"""Définit le groupe de paramètres des analyses des trajectoires."""

from __future__ import annotations

from dataclasses import dataclass, field

from palm_tracer.Settings.Groups.BaseSettingGroup import BaseSettingGroup
from palm_tracer.Settings.Types import BaseSettingType, CheckBox, SpinInt


# --------------------------------------------------
@dataclass
class TrackAnalysis(BaseSettingGroup):
	"""
	Regroupe les paramètres des analyses des trajectoires.

	Paramètres regroupés :

	- ``Fit Length`` : durée en plans d'une fenêtre et nombre d'écarts du fit initial (4 par défaut).
	- ``Last to Exclude`` : nombre de grands écarts exclus des fits globaux (0 par défaut).
	- ``3D`` (:class:`~palm_tracer.Settings.Types.CheckBox.CheckBox`) : prend en compte la coordonnée Z.
	"""

	label: str = "Track Analysis"
	"""Libellé du groupe affiché dans l'interface."""
	_settings: dict[str, BaseSettingGroup | BaseSettingType] = field(init=False, default_factory=lambda: {
			"Fit Length":      SpinInt("Fit Length", "Window duration and number of initial MSD lags, in planes.", 4, [2, 1000], 1),
			"Last to Exclude": SpinInt("Last to Exclude", "Number of largest MSD lags excluded from global fits.", 0, [0, 10000], 1),
			"3D":                CheckBox("3D", "Use the Z-axis during track analysis.", False)
			})
	"""Paramètres du groupe, créés indépendamment pour chaque instance."""


# --------------------------------------------------
if __name__ == "__main__":
	import sys

	from qtpy.QtWidgets import QApplication, QVBoxLayout, QWidget

	app = QApplication(sys.argv)
	w = QWidget()
	lay = QVBoxLayout(w)  # Crée et affecte la mise en page au widget
	group = TrackAnalysis()
	lay.addWidget(group.get_ui().widget)
	lay.addStretch(1)
	w.show()
	sys.exit(app.exec_())
