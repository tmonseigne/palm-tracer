"""
Fichier contenant la classe :class:`FileList` dérivée de :class:`.BaseSettingType`, qui permet la gestion d'un paramètre type liste de fichiers.
"""

from dataclasses import dataclass, field
from typing import Any

from qtpy.QtCore import Qt
from qtpy.QtWidgets import QComboBox, QFileDialog, QHBoxLayout, QPushButton

from palm_tracer.Settings.Types.BaseSettingType import BaseSettingType


##################################################
@dataclass
class FileList(BaseSettingType):
	"""
	Classe pour un paramètre spécifique de type recherche de fichier.

	Attributs :
			- **label (str)** : Nom du paramètre à afficher.
			- **_layout (QFormLayout)** : Le calque associé à ce paramètre, initialisé par défaut à un QFormLayout.
			- **default (int)** : Valeur par défaut du paramètre (aucun fichier).
		- **items** (:class:`list[str]`) : Liste des fichiers actuels.
			- **box (QComboBox)** : ComboBox affichant les fichiers de la liste.
		- **buttons** (:class:`dict[str, QPushButton]`) : Boutons d'action [+], [-], [clear].
	"""

	default: int = -1
	"""Valeur par défaut du paramètre."""
	items: list[str] = field(default_factory=lambda: [])
	"""Liste des fichiers actuels."""
	value: int = field(init=False, default=-1)
	"""Valeur actuelle du paramètre."""
	box: QComboBox = field(init=False)
	"""Objet QT permettant de manipuler le paramètre."""
	buttons: dict[str, QPushButton] = field(init=False)
	"""Boutons d'action [+], [-], [clear]."""

	# ==================================================
	# region Accesseurs
	# ==================================================
	##################################################
	def get_value(self) -> int:
		self.value = self.box.currentIndex()
		return self.value

	##################################################
	def set_value(self, value: int):
		if 0 <= value < len(self.items):
			self.value = value
			self.box.setCurrentIndex(value)

	##################################################
	def get_selected(self) -> str: return self.items[self.get_value()]

	##################################################
	def get_list(self) -> list[str]: return self.items

	# ==================================================
	# endregion Accesseurs
	# ==================================================


	##################################################
	def update_box(self):
		"""Mets à jour la ComboBox pour refléter la liste actuelle des fichiers."""
		self.box.clear()
		self.box.addItems(self.items)

	##################################################
	def add_file(self):  # pragma: no cover
		"""Ajoute un fichier à la liste via un QFileDialog."""
		# Déterminer le répertoire initial pour la boîte de dialogue
		initial_dir = (self.items[-1] if self.items else ".")  # Utiliser le dernier fichier ou le répertoire courant
		file_name, _ = QFileDialog.getOpenFileName(None, "Sélectionner un fichier", initial_dir, "Tous les fichiers (*)")
		if file_name:
			self.items.append(file_name)
			self.update_box()

	##################################################
	def remove_file(self):  # pragma: no cover
		"""Supprime le fichier actuellement sélectionné dans la :class:`QComboBox`."""
		current_index = self.box.currentIndex()
		if 0 <= current_index < len(self.items):
			self.items.pop(current_index)
			self.update_box()

	##################################################
	def clear_files(self):
		"""Vide la liste des fichiers."""
		self.items = []
		self.update_box()

	# ==================================================
	# region Sérialisation
	# ==================================================
	##################################################
	def to_dict(self) -> dict[str, Any]:
		return {"type": type(self).__name__, "label": self.label, "default": self.default, "items": self.items, "value": self.value}

	# ==================================================
	# endregion Sérialisation
	# ==================================================


	##################################################
	@classmethod
	def from_dict(cls, data: dict[str, Any]) -> "FileList":
		res = cls(data.get("label", ""), data.get("default", 0), data.get("items", [""]))
		res.set_value(data.get("value", res.default))
		return res

	# ==================================================
	# region Initialization
	# ==================================================
	##################################################
	def initialize(self):
		super().initialize()							 # Appelle l'initialisation de la classe mère.
		self.box = QComboBox(None)						 # Création de la boite.
		self.box.setFixedWidth(150)	  # Réduire la largeur de la boite.
		self.update_box()								  # Ajout des choix possibles.
		self.set_value(self.default)					  # Définition de la valeur.

		# Créer les boutons d'action
		self.buttons = {"add": QPushButton("+"), "remove": QPushButton("-"), "clear": QPushButton("Clear")}
		self.buttons["add"].clicked.connect(self.add_file)
		self.buttons["remove"].clicked.connect(self.remove_file)
		self.buttons["clear"].clicked.connect(self.clear_files)

		# Créer un layout horizontal pour les boutons
		button_layout = QHBoxLayout()
		button_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)  # Définition de l'alignement du calque à gauche.
		button_layout.addWidget(self.buttons["add"])
		button_layout.addWidget(self.buttons["remove"])
		button_layout.addWidget(self.buttons["clear"])

		self.add_row(button_layout)
		self._layout.addRow(self.box)

	##################################################
	def reset(self):
		self.clear_files()

	# ==================================================
	# endregion Initialization
	# ==================================================
