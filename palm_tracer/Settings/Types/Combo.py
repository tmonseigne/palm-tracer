"""
Fichier contenant la classe :class:`Combo` dérivée de :class:`.BaseSettingType`, qui permet la gestion d'un paramètre type liste déroulante.
"""

from dataclasses import dataclass, field
from typing import Any

from qtpy.QtWidgets import QComboBox

from palm_tracer.Settings.Types.BaseSettingType import BaseSettingType


##################################################
@dataclass
class Combo(BaseSettingType):
	"""
	Classe pour un paramètre spécifique de type liste déroulante.

	Attributs :
			- **label (str)** : Nom du paramètre à afficher.
			- **_layout (QFormLayout)** : Le calque associé à ce paramètre, initialisé par défaut à un QFormLayout.
			- **default (int)** : Valeur par défaut du paramètre.
		- **items** (:class:`list[str]`) : Choix de la liste déroulante.
			- **value (int)** : Valeur actuelle du paramètre.
			- **box (QComboBox)** : Objet QT permettant de manipuler le paramètre.
	"""

	default: int = 0
	"""Valeur par défaut du paramètre."""
	items: list[str] = field(default_factory=lambda: [""])
	"""Choix de la liste déroulante."""
	value: int = field(init=False, default=0)
	"""Valeur actuelle du paramètre."""
	box: QComboBox = field(init=False)
	"""Objet QT permettant de manipuler le paramètre."""

	# ==================================================
	# region Accesseurs
	# ==================================================
	##################################################
	def get_value(self) -> int:
		self.value = self.box.currentIndex()
		return self.value

	##################################################
	def set_value(self, value: int):
		self.value = value
		self.box.setCurrentIndex(value)

	# ==================================================
	# endregion Accesseurs
	# ==================================================


	# ==================================================
	# region Parsing
	# ==================================================
	##################################################
	def to_dict(self) -> dict[str, Any]:
		return {"type": type(self).__name__, "label": self.label, "default": self.default, "items": self.items, "value": self.value}

	# ==================================================
	# endregion  Parsing
	# ==================================================

	##################################################
	@classmethod
	def from_dict(cls, data: dict[str, Any]) -> "Combo":
		res = cls(data.get("label", ""), data.get("default", 0), data.get("items", [""]))
		res.set_value(data.get("value", res.default))
		return res

	# ==================================================
	# region Initialization
	# ==================================================
	##################################################
	def initialize(self):
		super().initialize()							  # Appelle l'initialisation de la classe mère.
		self.box = QComboBox(None)						 # Création de la boite.
		self.box.setFixedWidth(150)		# Réduire la largeur de la boite.
		self.box.addItems(self.items)					 # Ajout des choix possibles.
		self.set_value(self.default)  # .					Définition de la valeur.
		self.add_row(self.box)							 # Ajoute la liste déroulante au calque.

	# ==================================================
	# endregion Initialization
	# ==================================================

	##################################################
	def reset(self): self.set_value(0)
