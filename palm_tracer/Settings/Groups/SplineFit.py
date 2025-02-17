"""
Fichier contenant la classe :class:`SplineFit` dérivée de :class:`.BaseSettingGroup`,
qui regroupe les paramètres d'ajustement de spline nécessaires à la configuration de PALM Tracer.
"""

from dataclasses import dataclass

from palm_tracer.Settings.Groups.BaseSettingGroup import BaseSettingGroup


##################################################
@dataclass
class SplineFit(BaseSettingGroup):
	"""
	Classe contenant les paramètres du Spline Fit :

	Attributs :

	"""

	label: str = "Spline Fit"
	"""Libellé du groupe affiché dans l'interface."""
	setting_list = {}
