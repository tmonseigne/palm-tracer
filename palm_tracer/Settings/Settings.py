"""Gère la configuration, la sérialisation et l'organisation des paramètres de PALM Tracer."""

from __future__ import annotations

from collections.abc import Callable
from contextlib import AbstractContextManager, ExitStack
from dataclasses import dataclass, field
from typing import Any, cast

from palm_tracer.Settings.Groups.BaseSettingGroup import BaseSettingGroup
from palm_tracer.Settings.Groups.BaseUIGroup import BaseUIGroup
from palm_tracer.Settings.Groups.Batch import Batch
from palm_tracer.Settings.Groups.BeadsExtraction import BeadsExtraction
from palm_tracer.Settings.Groups.BlinkingReconnection import BlinkingReconnection
from palm_tracer.Settings.Groups.Calibration import Calibration
from palm_tracer.Settings.Groups.Filters import Filters
from palm_tracer.Settings.Groups.Gallery import Gallery
from palm_tracer.Settings.Groups.Graph import Graph
from palm_tracer.Settings.Groups.HR import HR
from palm_tracer.Settings.Groups.Localization import Localization
from palm_tracer.Settings.Groups.TrackAnalysis import TrackAnalysis
from palm_tracer.Settings.Groups.Tracking import Tracking
from palm_tracer.Settings.ROIManager import ROIManager
from palm_tracer.Settings.Types import CheckInt, SignalWrapper, SpinInt
from palm_tracer.Tools import Ui


# --------------------------------------------------
@dataclass
class Settings:
	"""
	Centralise les groupes de paramètres de PALM Tracer.

	La classe construit les groupes, crée leurs représentations Qt et assure leur sérialisation vers les formats compact et détaillé.
	"""

	_settings: dict[str, BaseSettingGroup] = field(init=False, default_factory=dict[str, BaseSettingGroup])
	"""Dictionnaire de groupes de paramètres."""
	_uis: dict[str, dict[str, BaseUIGroup]] = field(init=False, default_factory=lambda: dict[str, dict[str, BaseUIGroup]]())
	"""Dictionnaire des interfaces qui ont été créées pour ce groupe de paramètres."""
	_signal: SignalWrapper = field(init=False, default_factory=SignalWrapper)
	"""Notification globale regroupant les cascades entre groupes de paramètres."""
	rois: ROIManager = field(init=False)
	"""Manager des zones d'intérêts."""

	# ==================================================
	# region Initialisation
	# ==================================================
	def __post_init__(self):
		"""Méthode appelée automatiquement après l'initialisation du dataclass."""
		self._settings = dict[str, BaseSettingGroup]()
		list_settings = [Batch, Calibration, Localization, BeadsExtraction, Tracking, BlinkingReconnection, TrackAnalysis,
						 Gallery, Graph, HR, Filters]
		for setting in list_settings: self._settings[setting.__name__] = setting()
		self._settings["Tracking"]["Max Distance"].sync(self._settings["BlinkingReconnection"]["Max Distance"])
		self.rois = ROIManager(cast(CheckInt, self.filters["ROI"]), cast(SpinInt, self.hr["Ratio"]))
		self.batch.connect(self._update_filter_limits)
		for group in self._settings.values(): group.connect_after(self._signal.emit)

	# --------------------------------------------------
	def _update_filter_limits(self, _value: Any = None):
		"""Ajuste les bornes des filtres à la profondeur du lot actif."""
		try: plane_count = self.batch.get_plane_count()
		except (OSError, ValueError, IndexError) as error:
			Ui.print_warning(f"Unable to read batch stack depth: {error}")
			return
		with self.filters.signal_blocked(emit_last=False):
			self.filters.update_limits(plane_count if plane_count is not None else 100000)

	# --------------------------------------------------
	def reset(self):
		"""Remet les valeurs par défaut des paramètres."""
		with self.signal_blocked():
			for setting in self._settings.values(): setting.reset()

	# ==================================================
	# endregion Initialisation
	# ==================================================

	# ==================================================
	# region Accesseurs
	# ==================================================
	def get_ui(self, name: str = "default") -> dict[str, BaseUIGroup]:
		"""
		Retourne un dictionnaire d'objets :class:`.BaseUIGroup` (un par groupe de paramètres), existants ou les créés si nécessaire.

		:param name: Nom de l'interface dans le dictionnaire.
		"""
		if name in self._uis: return self._uis[name]
		ui = dict[str, BaseUIGroup]()
		for key, setting in self._settings.items(): ui[key] = setting.get_ui(name)
		self._uis[name] = ui  # Ajoute l'UI au dictionnaire
		return ui

	# --------------------------------------------------
	def clean_ui(self, name: str = "default"):
		"""
		Supprime récursivement les interfaces Qt associées au nom donné.

		:param name: Nom de l'interface dans le dictionnaire.
		"""
		for setting in self._settings.values(): setting.clean_ui(name)

	# --------------------------------------------------
	@property
	def batch(self) -> Batch:
		"""Groupe de paramètres liés au batch (:class:`~palm_tracer.Settings.Groups.Batch.Batch`)."""
		return cast(Batch, self._settings["Batch"])

	# --------------------------------------------------
	@property
	def calibration(self) -> Calibration:
		"""Groupe de paramètres liés à la calibration (:class:`~palm_tracer.Settings.Groups.Calibration.Calibration`)."""
		return cast(Calibration, self._settings["Calibration"])

	# --------------------------------------------------
	@property
	def localization(self) -> Localization:
		"""Groupe de paramètres liés à la localisation (:class:`~palm_tracer.Settings.Groups.Localization.Localization`)."""
		return cast(Localization, self._settings["Localization"])

	# --------------------------------------------------
	@property
	def beads(self) -> BeadsExtraction:
		"""Groupe de paramètres liés à l'extraction des billes (:class:`~palm_tracer.Settings.Groups.BeadsExtraction.BeadsExtraction`)."""
		return cast(BeadsExtraction, self._settings["BeadsExtraction"])

	# --------------------------------------------------
	@property
	def tracking(self) -> Tracking:
		"""Groupe de paramètres liés au suivi (:class:`~palm_tracer.Settings.Groups.Tracking.Tracking`)."""
		return cast(Tracking, self._settings["Tracking"])

	# --------------------------------------------------
	@property
	def blinking(self) -> BlinkingReconnection:
		""" Groupe de paramètres liés à la correction du scintillement (:class:`~palm_tracer.Settings.Groups.BlinkingReconnection.BlinkingReconnection`)."""
		return cast(BlinkingReconnection, self._settings["BlinkingReconnection"])

	# --------------------------------------------------
	@property
	def track_analysis(self) -> TrackAnalysis:
		"""Groupe de paramètres liés aux analyses des trajectoires (:class:`~palm_tracer.Settings.Groups.TrackAnalysis.TrackAnalysis`)."""
		return cast(TrackAnalysis, self._settings["TrackAnalysis"])

	# --------------------------------------------------
	@property
	def gallery(self) -> Gallery:
		"""Groupe de paramètres liés à la génération de galerie (:class:`~palm_tracer.Settings.Groups.Gallery.Gallery`)."""
		return cast(Gallery, self._settings["Gallery"])

	# --------------------------------------------------
	@property
	def hr(self) -> HR:
		"""Groupe de paramètres liés à la Visualisation haute-résolution (:class:`~palm_tracer.Settings.Groups.HR.HR`)."""
		return cast(HR, self._settings["HR"])

	# --------------------------------------------------
	@property
	def graph(self) -> Graph:
		"""Groupe de paramètres liés à la Visualisation graphique (:class:`~palm_tracer.Settings.Groups.Graph.Graph`)."""
		return cast(Graph, self._settings["Graph"])

	# --------------------------------------------------
	@property
	def filters(self) -> Filters:
		"""Groupe de paramètres liés au filtrage (:class:`~palm_tracer.Settings.Groups.Filters.Filters`)."""
		return cast(Filters, self._settings["Filters"])

	# ==================================================
	# endregion Accesseurs
	# ==================================================

	# ==================================================
	# region Sérialisation
	# ==================================================
	def to_compact_dict(self) -> dict[str, Any]:
		"""Renvoie un dictionnaire minimal contenant la valeur du setting."""
		res = {"PALM Tracer Settings": {name: obj.to_compact_dict() for name, obj in self._settings.items()}}
		res["PALM Tracer Settings"]["ROIs"] = self.rois.to_dict_list()
		return res

	# --------------------------------------------------
	def update_from_compact_dict(self, data: dict[str, Any]):
		"""Met à jour la classe à partir d'un dictionnaire minimal."""
		with self.signal_blocked():
			groups = data["PALM Tracer Settings"]
			for name, obj in self._settings.items():
				if name in groups: obj.update_from_compact_dict(groups[name])
			if "ROIs" in groups: self.rois.from_dict_list(groups["ROIs"])
			self._update_filter_limits()

	# ==================================================
	# endregion Sérialisation
	# ==================================================

	# ==================================================
	# region Entrées-sorties
	# ==================================================
	def tostring(self) -> str:
		"""
		Retourne une chaîne de caractères correspondant à la liste des paramètres.

		:return: Une description textuelle des paramètres de PALM Tracer.
		"""
		msg = "Settings :\n"
		for key, setting in self._settings.items():
			msg += f"  - {key} :\n{setting.tostring('    ')}"
		return msg

	# --------------------------------------------------
	def __str__(self) -> str:
		"""
		Retourne une représentation textuelle de l'objet.

		:return: Représentation textuelle de l'objet.
		"""
		return self.tostring()

	# ==================================================
	# endregion Entrées-sorties
	# ==================================================


	# ==================================================
	# region Signaux
	# ==================================================
	def connect(self, f: Any):
		"""
		Connecte une fonction ou un slot à la notification finale des changements de paramètres.

		:param f: Fonction ou slot appelé avec :obj:`None` après synchronisation des groupes.
		"""
		self._signal.connect(f)

	# --------------------------------------------------
	def connect_after(self, f: Any):
		"""
		Connecte une notification après les callbacks ordinaires de la configuration.

		:param f: Fonction ou slot appelé avec :obj:`None` après les observateurs des paramètres.
		"""
		self._signal.connect_after(f)

	# --------------------------------------------------
	def disconnect(self, f: Callable[[Any], None] | None = None):
		"""
		Déconnecte un observateur de la notification globale, sans retirer les dépendances internes.

		:param f: Fonction ou slot à déconnecter.
		:return: Nombre de slots déconnectés.
		"""
		return self._signal.disconnect(f)

	# --------------------------------------------------
	def signal_blocked(self, emit_last: bool = True) -> AbstractContextManager[Any]:
		"""
		Blocage des signaux pour l'intégralité des paramètres.

		:param emit_last: Publie les notifications finales des groupes et de la configuration, ou les rend silencieuses.
		:return: Retourne un context manager utilisable avec ``with ...:``.
		"""
		# if not self._settings: return nullcontext() # On n'a pas de settings vide
		# noinspection PyAbstractClass
		stack = ExitStack()
		stack.enter_context(self._signal.blocked(emit_last))
		for group in self._settings.values(): stack.enter_context(group.signal_blocked(emit_last))
		return stack


# --------------------------------------------------
if __name__ == "__main__":
	import sys

	from qtpy.QtWidgets import QApplication, QVBoxLayout, QWidget

	app = QApplication(sys.argv)
	w = QWidget()
	lay = QVBoxLayout(w)  # Crée et affecte la mise en page au widget
	settings = Settings()
	setting_ui = settings.get_ui()

	lay.addWidget(setting_ui["Batch"].widget)
	lay.addWidget(setting_ui["Calibration"].widget)
	lay.addWidget(setting_ui["Localization"].widget)
	lay.addStretch(1)
	w.show()
	sys.exit(app.exec_())
