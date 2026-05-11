"""
Fichier contenant la classe :class:`BaseSettingType` et ses sous-classes pour la gestion des paramètres d'interface utilisateur.

Ce module définit la classe abstraite :class:`BaseSettingType`,
qui sert de base pour la création de différents types de paramètres dans une interface utilisateur Qt.
Les sous-classes permettent de gérer des paramètres spécifiques tels que les entiers, les flottants et les listes déroulantes.
Ces classes sont utilisées pour créer et configurer des widgets de paramètres dans une interface graphique.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, cast, Optional

from qtpy.QtWidgets import QPushButton

from palm_tracer.Settings.Types.BaseUI import BaseUI
from palm_tracer.Settings.Types.SignalWrapper import SignalWrapper


##################################################
@dataclass
class BaseSettingType:
	"""
	Classe mère abstraite pour la gestion des paramètres dans l'interface utilisateur.

	Cette classe représente un paramètre d'interface utilisateur avec un calque spécifique.
	Elle est utilisée comme	base pour des paramètres plus spécifiques.
	Chaque paramètre pourra hériter de cette classe pour définir son comportement et ses options spécifiques.

	:param label: Nom du paramètre à afficher.
	:param tooltip: Description détaillée en overlay.
	"""

	label: str = ""
	"""Nom du paramètre à afficher (:class:`str`)."""
	tooltip: str = ""
	"""Description détaillée en overlay (:class:`str`)."""
	default: Any = field(init=False, default=None)
	"""Valeur par défaut du paramètre (:class:`str`, :class:`int`, :class:`float`...)."""
	_value: Any = field(init=False, default=None)
	"""Valeur actuelle du paramètre (:class:`str`, :class:`int`, :class:`float`...)."""
	_signal: SignalWrapper = field(init=False, default_factory=lambda: SignalWrapper())
	"""Signal permettant de communiquer avec l'interface."""
	_uis: dict[str, BaseUI] = field(init=False, default_factory=lambda: dict[str, BaseUI]())
	"""Dictionnaire des interfaces qui ont été créé pour ce paramètre."""

	# ==================================================
	# region Initialisation
	# ==================================================
	##################################################
	def reset(self):
		"""Réinitialise le paramètre à sa valeur par défaut."""
		self.value = self.default

	# ==================================================
	# endregion Initialisation
	# ==================================================


	# ==================================================
	# region Getter/Setter
	# ==================================================
	def get_ui(self, name: str = "default") -> BaseUI:
		"""
		Retourne un objet :class:`.BaseUI`, existant ou le créé si necessaire.

		:param name: Nom de l'interface dans le dictionnaire
		"""
		raise NotImplementedError("La méthode 'get_ui' doit être implémentée dans la sous-classe.")

	##################################################
	@property
	def value(self) -> Any:
		"""Valeur actuelle du paramètre (:class:`str`, :class:`int`, :class:`float`...)."""
		return True

	##################################################
	@value.setter
	def value(self, value: Any):
		"""Valeur actuelle du paramètre (:class:`str`, :class:`int`, :class:`float`...)."""
		pass

	##################################################
	def set_value_from_ui(self, value: Any):
		"""Met à jour la valeur à chaque modification de l'UI (appelle le setter)."""
		self.value = value

	# ==================================================
	# endregion Getter/Setter
	# ==================================================

	# ==================================================
	# region Hide and Seek
	# ==================================================
	##################################################
	def hide(self):
		"""Cache le paramètre."""
		for ui in self._uis.values(): ui.hide()

	##################################################
	def show(self):
		"""Affiche le paramètre."""
		for ui in self._uis.values(): ui.show()

	# ==================================================
	# endregion Hide and Seek
	# ==================================================

	# ==================================================
	# region Parsing
	# ==================================================
	##################################################
	@classmethod
	def from_dict(cls, data: dict[str, Any]) -> "BaseSettingType":
		"""Créé une instance de la classe à partir d'un dictionnaire."""
		res = cls(data.get("label", ""))
		res.update_from_dict(data)
		return res

	##################################################
	def update_from_dict(self, data: dict[str, Any]):
		"""Mets à jour la classe à partir d'un dictionnaire."""
		raise NotImplementedError("La méthode 'update_from_dict' doit être implémentée dans la sous-classe.")

	##################################################
	def to_dict(self) -> dict[str, Any]:
		"""Renvoie un dictionnaire contenant toutes les informations de la classe."""
		raise NotImplementedError("La méthode 'to_dict' doit être implémentée dans la sous-classe.")

	# ==================================================
	# region Sérialisation
	# ==================================================
	##################################################
	def to_compact_dict(self) -> dict[str, Any]:
		"""Renvoie un dictionnaire minimal contenant la valeur du setting."""
		return {"value": self.value}

	##################################################
	def update_from_compact_dict(self, data: dict[str, Any]):
		"""Met à jour la classe à partir d'un dictionnaire minimal."""
		self.value = data["value"]  # Appel du Setter

	# ==================================================
	# endregion Sérialisation
	# ==================================================

	# ==================================================
	# endregion Parsing
	# ==================================================

	# ==================================================
	# region Signals
	# ==================================================
	##################################################
	def connect_button(self, f: Any, ui_name: str = "default", n: int = 0):
		"""
		Connecte un boutton directement et non le setting en lui-même.

		:param f: Fonction ou slot à connecter.
		:param ui_name: Nom de l'interface à connecter.
		:param n: Numéro de la boite contenant le Boutton
		"""
		if ui_name in self._uis:
			b = cast(QPushButton, self._uis[ui_name].boxes[n])
			b.clicked.connect(f)

	##################################################
	def connect(self, f: Any):
		"""
		Connecte une fonction ou un slot au signal encapsulé.

		:param f: Fonction ou slot à connecter.
		"""
		self._signal.connect(f)  # Connexion de la fonction fournie au signal.

	##################################################
	def disconnect(self, f: Optional[Any] = None) -> int:
		"""
		Déconnecte ``f`` si fourni, sinon **tous** les slots. Retourne le nombre de déconnecté.

		:param f: Fonction ou slot à déconnecter.
		:return: Nombre de slots déconnectés.
		"""
		return self._signal.disconnect(f)

	##################################################
	def emit(self, value: Any = None):
		"""
		Émet le signal encapsulé.

		Utilisé pour notifier les parties de l'application abonnées au signal.

		:param value: Valeur à émettre.
		"""
		self._signal.emit(value)  # Émission du signal.

	def signal_blocked(self, emit_last: bool = True) -> SignalWrapper.BlockCtx:
		"""
		Contexte de blocage des signaux de ce paramètre.

		:param emit_last: Si ``True``, émet la dernière valeur à la fin du blocage.
		                  Si ``False``, ignore toutes les émissions reçues pendant le blocage.
		"""
		return self._signal.blocked(emit_last)
