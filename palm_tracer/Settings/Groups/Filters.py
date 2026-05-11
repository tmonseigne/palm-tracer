"""
Fichier contenant la classe :class:`Filters` dérivée de :class:`.BaseSettingGroup`,
qui regroupe les paramètres de filtrage nécessaires à la configuration de PALM Tracer.

.. todo:: Vérifier l'ordre de grandeur et les valeurs par défaut des paramètres des filtres
	      intensité c'est intensité intégré de la localisation donc potentiellement beaucouppppppp
"""

from dataclasses import dataclass, field
from typing import cast

from qtpy.QtWidgets import QFormLayout, QHBoxLayout, QPushButton

from palm_tracer.Settings.Groups.BaseSettingGroup import BaseSettingGroup
from palm_tracer.Settings.Groups.FiltersL import FiltersL
from palm_tracer.Settings.Groups.FiltersT import FiltersT
from palm_tracer.Settings.Types import CheckBox, CheckRangeInt


##################################################
@dataclass
class Filters(BaseSettingGroup):
	"""
	Classe contenant les paramètres de filtrage :

	Attributs :
		- **Save** (:class:`CheckBox <palm_tracer.Settings.Types.CheckBox.CheckBox>`) :
		  Sauvegarde les éléments une fois filtrés (dans un fichier séparé du fichier non filtré)  (par défaut : `False`).
		- **Plane** (:class:`CheckRangeInt <palm_tracer.Settings.Types.CheckRangeInt.CheckRangeInt>`) :
		  Intervalle de plans sélectionné (par défaut : `[1,10000]`).
		- **Localization** (:class:`FiltersL <palm_tracer.Settings.Groups.FiltersL.FiltersL>`) : Paramètres de filtrage de la Localisation.
		- **Tracks** (:class:`FiltersT <palm_tracer.Settings.Groups.FiltersT.FiltersT>`) : Paramètres de filtrage du Tracking.
	"""

	label: str = "Filters"
	"""Libellé du groupe affiché dans l'interface."""
	setting_list = {
			"Save":         [CheckBox, ["Save filtered", "Save filtered datas in _filtered.csv file.", False]],
			"Plane":        [CheckRangeInt, ["Plane", "", [1, 100000], [1, 100000]]],
			"Localization": [FiltersL, []],
			"Tracks":       [FiltersT, []]
			}
	_inner_groups = ["Localization", "Tracks"]

	buttons: dict[str, QPushButton] = field(init=False)
	"""Boutons d'action Reset, Update, Save (:class:`dict[str, QPushButton]`)."""

	##################################################
	@property
	def localization(self) -> FiltersL:
		"""Groupe de paramètres liés aux filtres sur la localization (:class:`~palm_tracer.Settings.Groups.FiltersL.FiltersL`)."""
		return cast(FiltersL, self._settings["Localization"])

	##################################################
	@property
	def tracking(self) -> FiltersT:
		"""Groupe de paramètres liés aux filtres sur le suivi (:class:`~palm_tracer.Settings.Groups.FiltersT.FiltersT`)."""
		return cast(FiltersT, self._settings["Tracks"])

	##################################################
	def initialize_ui(self):
		super().initialize_ui()
		self.remove_header()
		self._settings["Localization"].always_active()
		self._settings["Tracks"].always_active()

		# Créer les boutons d'action
		self.buttons = {"reset": QPushButton("Reset"), "update": QPushButton("Update"), "save": QPushButton("Save")}
		# Créer un layout horizontal pour les boutons
		actions = QHBoxLayout()
		actions.addWidget(self.buttons["reset"])
		actions.addWidget(self.buttons["update"])
		actions.addWidget(self.buttons["save"])

		layout = cast(QFormLayout, self._widget.layout())
		layout.addRow(actions)

	##################################################
	def deactivate_filters(self):
		"""Désactive tous les filtres."""
		self._settings["Save"].value = False
		self._settings["Plane"].active = False
		fl = cast(FiltersL, self._settings["Localization"])
		fl.deactivate_filters()
		ft = cast(FiltersT, self._settings["Tracks"])
		ft.deactivate_filters()

	##################################################
	def update_limits(self, x_max: int | None = None, y_max: int | None = None, plane_max: int | None = None):
		"""Met à jour le min et le max de certains filtres."""
		with self.signal_blocked():
			if plane_max is not None:
				s = cast(CheckRangeInt, self._settings["Plane"])
				s.limits = [s.limits[0], plane_max]
				ft = cast(FiltersT, self._settings["Tracks"])
				s = cast(CheckRangeInt, ft["Length"])
				s.limits = [s.limits[0], plane_max]
			fl = cast(FiltersL, self._settings["Localization"])
			if x_max is not None:
				s = cast(CheckRangeInt, fl["X"])
				s.limits = [s.limits[0], x_max]
			if y_max is not None:
				s = cast(CheckRangeInt, fl["Y"])
				s.limits = [s.limits[0], y_max]


##################################################
if __name__ == "__main__":
	import sys

	from qtpy.QtWidgets import QApplication, QVBoxLayout, QWidget

	app = QApplication(sys.argv)
	w = QWidget()
	lay = QVBoxLayout(w)  # Crée et affecte la mise en page au widget
	group = Filters()
	w.layout().addWidget(group.widget)
	w.show()
	sys.exit(app.exec_())
