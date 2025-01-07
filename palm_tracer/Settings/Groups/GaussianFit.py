"""
Fichier contenant la classe :class:`GaussianFit` dérivée de :class:`.BaseSettingGroup`,
qui regroupe les paramètres d'ajustement gaussien nécessaires à la configuration de PALM Tracer.
"""

from dataclasses import dataclass

from palm_tracer.Settings.Groups.BaseSettingGroup import BaseSettingGroup
from palm_tracer.Settings.Types import CheckBox, SpinFloat


##################################################
@dataclass
class GaussianFit(BaseSettingGroup):
	"""
	Classe contenant les paramètres du Gaussian Fit :

	Attributs :
		- **Sigma** (:class:`SpinFloat <palm_tracer.Settings.Types.SpinFloat.SpinFloat>`) : Paramètre σ pour l'ajustement gaussien (par défaut : `1.0`).
			- **Sigma Fixed (CheckBox)** : Indique si le paramètre σ est fixe ou non (par défaut : True).
		- **Theta** (:class:`SpinFloat <palm_tracer.Settings.Types.SpinFloat.SpinFloat>`) : Paramètre θ pour l'ajustement gaussien (par défaut : `1.0`).
			- **Theta Fixed (CheckBox)** : Indique si le paramètre θ est fixe ou non (par défaut : True).
	"""

	label: str = "Gaussian Fit"
	"""Libellé du groupe affiché dans l'interface."""
	setting_list = {
			"Sigma": [SpinFloat, ["σ", 1.0, 0.0, 10.0, 0.1]],
			"Sigma Fixed": [CheckBox, ["Fixed", False]],
			"Theta": [SpinFloat, ["θ", 1.0, 0.0, 10.0, 0.1]],
			"Theta Fixed": [CheckBox, ["Fixed", False]],
			}
