"""
Ce sous-package gère les paramètres de configuration et l'interface utilisateur de ces paramètres.

**Composants principaux** :

- `Settings` : Classe principale pour la gestion des paramètres.
- `SettingTypes` : Ensemble de classes et d'outils pour créer et manipuler les éléments de l'interface utilisateur, tels que les paramètres ajustables.

**Fonctionnalités principales** :

- Permet un accès direct aux classes principales via `from palm_tracer.Settings import <classe>`.
- Tous les modules peuvent être importés directement via `from palm_tracer.Settings  import <module>`.00000000000000000000000000000000000000000000o<;

"""

# Importation explicite des classes pour qu'elles soient accessibles directement
from .BaseSettingGroup import BaseSettingGroup
from .Calibration import Calibration
from .Settings import Settings

# Définir la liste des symboles exportés
__all__ = ["Settings", "BaseSettingGroup", "Calibration", "SettingTypes"]
