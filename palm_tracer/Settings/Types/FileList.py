"""Définit un paramètre contenant une liste de fichiers."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional, cast

from qtpy.QtCore import QSignalBlocker
from qtpy.QtWidgets import QComboBox, QFileDialog, QHBoxLayout, QLabel, QPushButton, QVBoxLayout

from palm_tracer.Settings.Types.BaseSettingType import BaseSettingType
from palm_tracer.Settings.Types.BaseUIType import BaseUIType
from palm_tracer.Tools import Ui


# --------------------------------------------------
@dataclass
class FileList(BaseSettingType):
	"""
	Représente un paramètre contenant une liste de fichiers et une sélection active.

	:param label: Libellé affiché dans l'interface.
	:param tooltip: Description affichée dans l'infobulle.
	:param extensions: Extensions autorisées en minuscules, ou tuple vide pour accepter tous les fichiers.
	:param file_filter: Filtre affiché par le sélecteur de fichiers.
	"""

	extensions: tuple[str, ...] = ()
	"""Extensions acceptées à l'ajout ; un tuple vide ne limite pas les extensions."""
	file_filter: str = "All files (*)"
	"""Filtre du sélecteur, cohérent avec les extensions autorisées."""
	default: int = field(init=False, default=-1)
	"""Valeur (position dans la liste) par défaut du paramètre (:class:`int`)."""
	_value: int = field(init=False, default=-1)
	"""Valeur (position dans la liste) actuelle du paramètre (:class:`int`)."""

	_items: list[str] = field(init=False, default_factory=list)
	"""Liste des fichiers actuels (:class:`list[str]`)."""

	# --------------------------------------------------
	def reset(self):
		"""Vide la liste de fichiers et réinitialise la sélection."""
		self.clear_files()

	# ==================================================
	# region Accesseurs
	# ==================================================
	def get_ui(self, name: str = "default") -> BaseUIType:
		if name in self._uis: return self._uis[name]

		btn_add, btn_rem, btn_clr = QPushButton("Add"), QPushButton("Remove"), QPushButton("Clear")
		combo: QComboBox = QComboBox()

		ui = BaseUIType(layout=QVBoxLayout(), label=QLabel(self.label), boxes=[btn_add, btn_rem, btn_clr, combo])
		ui.set_tooltip(self.tooltip)  # .						   Ajout du Tooltip
		Ui.init_layout(ui.layout, 5, 5)

		combo.addItems(self._items)  # .							   Ajout des choix possibles.
		combo.currentIndexChanged.connect(self.set_value_from_ui)  # Connecte le changement de valeur pour que les autres UI se mettent à jour
		btn_add.clicked.connect(self.add_file)
		btn_rem.clicked.connect(self.remove_file)
		btn_clr.clicked.connect(self.clear_files)

		# Créer un layout horizontal pour les boutons
		actions = QHBoxLayout()
		actions.addWidget(btn_add)
		actions.addWidget(btn_rem)
		actions.addWidget(btn_clr)

		ui.layout.addLayout(actions)
		ui.layout.addWidget(combo)

		self._uis[name] = ui  # .								   Ajoute l'UI au dictionnaire
		return ui

	# --------------------------------------------------
	@property
	def value(self) -> int:
		"""Valeur actuelle du paramètre (position dans la liste en :class:`int`)."""
		return self._value

	# --------------------------------------------------
	@value.setter
	def value(self, value: int):
		"""Valeur actuelle du paramètre (position dans la liste en :class:`int`)."""
		if self._value == value: return
		self._value = value
		for ui in self._uis.values():
			b = cast(QComboBox, ui.boxes[3])
			with QSignalBlocker(b): b.setCurrentIndex(value)

		self.emit(value)

	# --------------------------------------------------
	@property
	def current_text(self) -> str:
		"""Valeur actuelle du paramètre (élément dans la liste en :class:`str`)."""
		return self._items[self.value] if 0 <= self.value < len(self._items) else ""

	# --------------------------------------------------
	@property
	def items(self) -> list[str]:
		"""Récupère la liste des éléments."""
		return self._items

	# --------------------------------------------------
	@items.setter
	def items(self, items: Optional[list[str]] = None):
		"""Met à jour les :class:`QComboBox` pour refléter la liste actuelle des options."""
		previous_value = self._value
		if items is not None: self._items = items
		for ui in self._uis.values():
			b = cast(QComboBox, ui.boxes[3])
			with QSignalBlocker(b):
				b.clear()
				b.addItems(self._items)
		self.value = 0
		if self._value == previous_value: self.emit(self._value)

	# ==================================================
	# endregion Accesseurs
	# ==================================================

	# ==================================================
	# region Sérialisation
	# ==================================================
	def to_compact_dict(self) -> dict[str, Any]:
		"""Renvoie l'indice sélectionné et la liste des fichiers pour la sauvegarde compacte."""
		return {"value": self._value, "items": self._items}

	# --------------------------------------------------
	def update_from_compact_dict(self, data: dict[str, Any]):
		"""
		Restaure les fichiers avant l'indice sélectionné depuis une sauvegarde compacte.

		:param data: Dictionnaire contenant les clés ``items`` et ``value``.
		"""
		self.items = data["items"]  # Récupération de la liste des éléments avant de mettre à jour la valeur
		self.value = data["value"]

	# ==================================================
	# endregion Sérialisation
	# ==================================================

	# ==================================================
	# region Fonctions de rappel
	# ==================================================

	def add_file(self):
		"""Ajoute des fichiers à la liste via un :class:`QFileDialog`."""
		# Déterminer le répertoire initial pour la boîte de dialogue
		initial_dir = (self._items[-1] if self._items else ".")  # Utiliser le dernier fichier ou le répertoire courant
		paths, _ = QFileDialog.getOpenFileNames(None, "Select files", initial_dir, self.file_filter)
		self.add_files(paths)

	# --------------------------------------------------
	def add_files(self, paths: list[str]):
		"""
		Ajoute les fichiers existants en triant uniquement le nouveau lot.

		Les dossiers, chemins inexistants et extensions non autorisées sont ignorés. Les doublons sont conservés,
		comme lors de l'ajout par la boîte de dialogue. Le dernier fichier ajouté est
		sélectionné et les interfaces sont synchronisées avec une seule notification.

		:param paths: Chemins locaux des fichiers à ajouter.
		"""
		valid_paths = sorted((path for path in paths if Path(path).is_file() and
							  (not self.extensions or Path(path).suffix.lower() in self.extensions)), key=str.casefold)
		if valid_paths:
			with self.signal_blocked():
				self._items.extend(valid_paths)
				self.items = self._items
				self.value = len(self._items) - 1

	# --------------------------------------------------
	def remove_file(self):
		"""Supprime le fichier actuellement sélectionné dans la :class:`QComboBox`."""
		current_index = self.value
		if 0 <= current_index < len(self._items):
			with self.signal_blocked():
				self._items.pop(current_index)
				self.items = None
				self.value = 0

	# --------------------------------------------------
	def clear_files(self):
		"""Vide la liste des fichiers."""
		with self.signal_blocked():
			self._items.clear()
			self.items = None
			self.value = -1
			self.emit()


# --------------------------------------------------
if __name__ == "__main__":
	import sys

	from qtpy.QtWidgets import QApplication, QFormLayout, QWidget

	app = QApplication(sys.argv)
	w = QWidget()
	form = QFormLayout(w)  # Crée et affecte la mise en page au widget
	setting = FileList("Test", "tooltip")
	setting.get_ui("default").attach_to_form(form)
	setting.get_ui("second").attach_to_form(form)
	counter = 0


	# --------------------------------------------------
	def add_setting_ui():
		"""Ajoute une nouvelle interface du paramètre au formulaire."""
		global counter
		counter += 1
		name = f"dynamic_{counter}"
		setting.get_ui(name).attach_to_form(form)


	button = QPushButton("Ajouter une UI")
	button.clicked.connect(add_setting_ui)
	form.addRow(button)
	w.show()
	sys.exit(app.exec_())
