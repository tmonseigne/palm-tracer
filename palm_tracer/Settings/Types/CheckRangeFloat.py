"""
Fichier contenant la classe :class:`CheckRangeInt` dérivée de :class:`.BaseSettingType`,
qui permet la gestion d'un paramètre type intervalle de nombre flottant.
"""

from dataclasses import dataclass, field
from typing import Any

from qtpy.QtCore import Qt
from qtpy.QtWidgets import QCheckBox, QDoubleSpinBox, QHBoxLayout, QLabel

from palm_tracer.Settings.Types.BaseSettingType import BaseSettingType


##################################################
@dataclass
class CheckRangeFloat(BaseSettingType):
	"""
	Classe pour un paramètre spécifique de type intervalle de nombre flottant.

	Attributs :
		- **label** (:class:`str`) : Nom du paramètre à afficher.
		- **_layout** (:class:`QFormLayout`) : Le calque associé à ce paramètre, initialisé par défaut à un :class:`QFormLayout`.
		- **_signal** (:class:`SignalWrapper`) : Signal permettant de communiquer avec l'interface.
		- **default** (:class:`[float, float]`) : Valeurs par défaut du paramètre.
		- **limit** (:class:`[float, float]`) : Valeurs minimale et maximale du paramètre.
		- **value** (:class:`[float, float]`) : Valeurs minimale et maximale actuelles du paramètre.
		- **precision** (:class:`int`) : Précision du paramètre.
		- **_active** (:class:`bool`) : Indicateur d'activation du paramètre.
		- **_checkbox** (:class:`QCheckBox`) : CheckBox pour activer le paramètre.
		- **box** (:class:`[QDoubleSpinBox, QDoubleSpinBox]`) : Objet QT permettant de manipuler le paramètre.
	"""

	default: list[float] = field(default_factory=lambda: [-1, 1])
	"""Valeur par défaut du paramètre."""
	limit: list[float] = field(default_factory=lambda: [-1, 1])
	"""Valeur limite du paramètre."""
	value: list[float] = field(init=False, default_factory=lambda: [-1, 1])
	"""Valeur actuelle du paramètre."""
	precision: int = 2
	"""Précision du paramètre."""

	_active: bool = field(init=False, default=False)
	"""Indicateur d'activation du paramètre."""
	_checkbox: QCheckBox = field(init=False)
	"""CheckBox pour activer le paramètre."""
	box: list[QDoubleSpinBox] = field(init=False, default_factory=lambda: [QDoubleSpinBox(), QDoubleSpinBox()])
	"""Objet QT permettant de manipuler le paramètre."""

	##################################################
	@property
	def active(self) -> bool:
		"""Permet la lecture de l'état actif."""
		return self._active

	##################################################
	@active.setter
	def active(self, value: bool):
		"""Contrôle la modification de l'état actif."""
		self._checkbox.setChecked(value)
		self.toggle_active(1 if value else 0)

	##################################################
	def get_value(self) -> list[float]:
		for i in range(2): self.value[i] = self.box[i].value()
		return self.value

	##################################################
	def set_value(self, value: list[float]):
		self.value = value
		for i in range(2): self.box[i].setValue(value[i])

	##################################################
	def to_dict(self) -> dict[str, Any]:
		return {"type":    type(self).__name__, "active": self._active, "label": self.label,
				"default": self.default, "limit": self.limit, "value": self.value, "precision": self.precision}

	##################################################
	def update_from_dict(self, data: dict[str, Any]):
		# Mise à jour des membres
		self.label = data.get("label", "")
		self.default = data.get("default", [-1, 1])
		self.limit = data.get("limit", [-1, 1])
		self.precision = data.get("precision", 2)
		self.active = data.get("active", False)

		# Mise à jour des boites QT
		for i in range(2):
			self.box[i].setRange(self.limit[0], self.limit[1])
			self.box[i].setDecimals(self.precision)
			self.set_value(data.get("value", self.default))

	# ==================================================
	# region Initialization
	# ==================================================
	##################################################
	def initialize(self):
		super().initialize()  # Appelle l'initialisation de la classe mère.

		# Check box
		self._checkbox = QCheckBox()
		self._checkbox.setChecked(self._active)
		self._checkbox.stateChanged.connect(self.toggle_active)

		# Spin box
		for i in range(2):
			self.box[i] = QDoubleSpinBox(None)						# Création de la boite.
			self.box[i].setAlignment(Qt.AlignmentFlag.AlignCenter)  # Définir l'alignement au centre.
			self.box[i].setFixedWidth(50)							# Réduit la largeur
			self.box[i].setRange(self.limit[0], self.limit[1])		# Définition du min, max.
			self.box[i].setValue(self.default[i])					# Définition de la valeur par défaut
			self.box[i].setDecimals(self.precision)					# Définition de la précision à afficher.
			self.box[i].setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)  # Supprime les flèches
			self.box[i].valueChanged.connect(self.emit)				# Définition du comportement lors de la modification des valeurs

		self.box[0].valueChanged.connect(self.check_min)  # Définition du comportement lors de la modification des valeurs
		self.box[1].valueChanged.connect(self.check_max)  # Définition du comportement lors de la modification des valeurs

		# Ligne du paramètre
		hbox = QHBoxLayout()
		hbox.setAlignment(Qt.AlignmentFlag.AlignLeft)  # Définir l'alignement l'alignement à gauche.
		hbox.addWidget(self._checkbox)
		hbox.addWidget(QLabel(self.label + " : "))
		hbox.addWidget(self.box[0])
		hbox.addWidget(QLabel(" → "))
		hbox.addWidget(self.box[1])

		self._layout.addRow(hbox)

	##################################################
	def reset(self): self.set_value(self.default)

	# ==================================================
	# endregion Initialization
	# ==================================================

	##################################################
	def toggle_active(self, state: int):
		"""Met à jour l'état actif du groupe lorsque la checkbox est modifiée."""
		self._active = bool(state)

	##################################################
	def check_min(self, value: float):
		"""S'assure que min ≤ max."""
		self.value[0] = value
		if self.value[0] > self.value[1]:
			self.box[1].setValue(self.value[0])  # Ajuste max si min dépasse max

	##################################################
	def check_max(self, value: float):
		"""S'assure que min ≤ max."""
		self.value[1] = value
		if self.value[1] < self.value[0]:
			self.box[0].setValue(self.value[1])  # Ajuste min si max est trop bas
