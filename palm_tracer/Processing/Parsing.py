"""Convertit et structure les entrées et sorties des DLL PALM."""

from __future__ import annotations

import numpy as np
import pandas as pd

# Titre des colonnes selon les fichiers et indications des colonnes entières
FILES_COLUMNS: dict[str, dict[str, list[str]]] = {
		"Meta":                 {
				"columns": ["Height", "Width", "Plane Number", "Pixel Size (nm)", "Exposure Time (s/frame)", "Intensity (photon/ADU)"],
				"types":   ["Height", "Width", "Plane Number"]
				},
		"Localization":         {
				"columns": ["Id", "Plane", "Index", "Channel", "X", "Y", "Z", "Integrated Intensity",
							"Sigma X", "Sigma Y", "Theta", "XY Quality", "Z Quality",
							"Intensity 0", "Intensity Offset", "Intensity", "Surface", "Circularity"],
				"types":   ["Id", "Plane", "Index", "Surface", "Channel"]
				},
		"Tracking":             {
				"columns": ["Track", "Plane", "Id", "X", "Y", "Z", "Integrated Intensity", "Surface"],
				"types":   ["Track", "Plane", "Id", "Surface"]
				},
		"Beads":                {
				"columns": ["Bead", "Plane", "Id", "X", "Y", "Z", "Integrated Intensity", "Sigma X", "Sigma Y", "Theta", "Surface"],
				"types":   ["Bead", "Plane", "Id", "Surface"]
				},
		"MSD":                  {
				"columns": ["Track", "Step"],
				"types":   ["Track"]
				},
		"Instant Diffusion":    {
				"columns": ["Track", "Window"],
				"types":   ["Track"]
				},
		"Fit":                  {
				"columns": ["Track", "Length", "Total Intensity", "D(0) (μm²/s)", "MSD(0) (μm²)", "MSE(0)"],
				"types":   ["Track", "Length"]
				},
		"Fit_1":                {
				"columns": ["A (μm²/s)", "B (μm²)", "MSE"],
				"types":   []
				},
		"Fit_2":                {
				"columns": ["Alpha", "B (μm²)", "MSE", "Average Speed (Last-First)(μm/s)"],
				"types":   []
				},
		"Fit_3":                {
				"columns": ["A (μm²)", "B (s)", "C (μm²)", "MSE", "Confinement Radius (μm)"],
				"types":   []
				},
		"Astigmatism 3D Model": {
				"columns": ["Z0", "W", "C3", "C4", "A"],
				"types":   []
				},
		}

TRACK_FIT_COLUMNS = [
		"Track", "Length", "Total Intensity",
		"Init D (µm²/s)", "Init B (µm²)", "Init Quality",
		"Lin D (µm²/s)", "Lin B (µm²)", "Lin Quality",
		"Pow α", "Pow K (µm²/plan^α)", "Pow V (µm/s)", "Pow Quality",
		"Exp A (µm²)", "Exp τ (s)", "Exp B (µm²)", "Exp Radius (µm)", "Exp Quality",
		]

TRACK_SERIES_COLUMNS = {
		"MSD": ("Lag", "µm²"),
		"InD": ("Window", "µm²/s"),
		"InV": ("Window", "µm/s"),
		}

COLS_FOR_TRACKING = ["Id", "Plane", "X", "Y"]
COLS_FOR_FITTING = ["Id", "Plane", "X", "Y", "Intensity", "Surface"]
MODEL_ROWS = ["X", "Y"]

# Dimensions utiles fréquemment
N_COL_META = len(FILES_COLUMNS["Meta"]["columns"])  # .									  Nombre de paramètres pour les métadonnées (6).
N_COL_TRC = len(FILES_COLUMNS["Tracking"]["columns"])  # .								  Nombre de paramètres pour le tracking (8).
N_COL_LOC = len(FILES_COLUMNS["Localization"]["columns"])  # .							  Nombre de paramètres pour le tracking (18).
SHAPE_MODEL = (len(MODEL_ROWS), len(FILES_COLUMNS["Astigmatism 3D Model"]["columns"]))  # Dimensions pour le model d'astigmatisme 3D (2,5).

TRACK_ANALYSIS_MIN = 1e-5  # .															  Valeur minimale au niveau des Analyses des trajectoires.


# ==================================================
# region Manipulation de DataFrame
# ==================================================
def apply_dataframe_type(data: pd.DataFrame, columns: list[str], numeric_type: str = "int32"):
	"""
	Force les colonnes en paramètres à adopter un type numérique.
	Vérifie la présence des colonnes avant la transformation pour éviter les problèmes et préserve les NaN s'ils sont présents.

	:param data: DataFrame à modifier.
	:param columns: Colonnes à modifier.
	:param numeric_type: Type à adopter.
	"""
	for key in columns:
		# Vérification en cas de DataFrame vide et conversion en entier nullable (préserve les NaN si présents)
		if key in data.columns: data[key] = pd.to_numeric(data[key], errors="coerce").astype(numeric_type)


# --------------------------------------------------
def rearrange_dataframe_columns(data: pd.DataFrame, columns: list[str], remaining: bool = True) -> pd.DataFrame:
	"""
	Réorganise les colonnes d'un DataFrame en mettant certaines en premier, avec l'option d'ajouter les colonnes restantes dans leur ordre d'origine.

	:param data: Le DataFrame à réorganiser.
	:param columns: Liste des noms de colonnes à placer en premier.
	:param remaining: Si ``True``, ajoute les colonnes non spécifiées après celles définies dans ``columns``.
	:return: Un nouveau DataFrame avec les colonnes réorganisées.
	:raises ValueError: Si une colonne spécifiée dans ``columns`` n'existe pas dans ``data``.
	"""
	# Vérifier que toutes les colonnes spécifiées existent dans le DataFrame
	missing_columns = [col for col in columns if col not in data.columns]
	if missing_columns:
		raise ValueError(f"Les colonnes suivantes sont absentes du DataFrame : {missing_columns}")

	if remaining:
		remaining_columns = [col for col in data.columns if col not in columns]  # Colonnes restantes (toutes sauf celles déjà définies)
		columns += remaining_columns  # .										   Ajout des colonnes restantes aux colonnes de départ

	if list(data.columns[:len(columns)]) == columns: return data  # .			   Optimisation : évite la copie si déjà bon ordre
	return data.loc[:, columns]  # .											   Réorganisation du DataFrame


# --------------------------------------------------
def log10_dataframe(data: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
	"""
	Applique un log en base 10 sur certaines colonnes du DataFrame (remplace par Nan les valeurs inférieures ou égales à 0).

	:param data: DataFrame à modifier.
	:param columns: Colonnes à modifier.
	:return: DataFrame avec les colonnes ayant été modifiées.
	"""
	with np.errstate(divide='ignore', invalid='ignore'):
		logged = np.where(data[columns] > 0, np.log10(data[columns]), np.nan)  # Remplace log(x<=0) par NaN pour éviter les -inf/erreurs
	data[columns] = pd.DataFrame(logged, index=data.index, columns=columns)
	return data


# ==================================================
# endregion Manipulation de DataFrame
# ==================================================

# ==================================================
# region Gestion des angles
# ==================================================
def degrees_to_radians(angle_deg: np.ndarray | pd.Series | float | list) -> np.ndarray:
	"""
	Convertit des angles en degrés vers des radians.

	.. math::
		\\theta_{rad} = \\theta_{deg} \\times \\frac{\\pi}{180}

	:param angle_deg: Angle(s) en degrés (scalaire, array NumPy ou Series pandas).
	:return: Angle(s) en radians.
	"""
	return np.asarray(angle_deg) * (np.pi / 180.0)


# --------------------------------------------------
def radians_to_degrees(angle_rad: np.ndarray | pd.Series | float | list) -> np.ndarray:
	"""
	Convertit des angles en radians vers des degrés.

	.. math::
		\\theta_{deg} = \\theta_{rad} \\times \\frac{180}{\\pi}

	:param angle_rad: Angle(s) en radians (scalaire, array NumPy ou Series pandas).
	:return: Angle(s) en degrés.
	"""
	return np.asarray(angle_rad) * (180.0 / np.pi)


# --------------------------------------------------
def wrap_angle(theta: np.ndarray | pd.Series | float | list, length: float = np.pi, center: bool = True) -> np.ndarray:
	"""
	Contraint des angles dans un intervalle sélectionné, exemple avec :math:`length = \\pi` et un intervalle centré.

	.. math::
		\\theta' \\in [-\\frac{\\pi}{2}, \\frac{\\pi}{2}[ \\quad\\quad \\text{and} \\quad\\quad
		\\theta' = (\\theta + \\frac{\\pi}{2}) \\bmod (\\pi) - \\frac{\\pi}{2}

	:param theta: Angles en radians.
	:param length: Longueur de l'intervalle.
	:param center: Définit l'intervalle à :math:`[-\\frac{limit}{2}, \\frac{limit}{2}[` si true, sinon :math:`[0, length[`.
	:return: Angles normalisés dans :math:`[-\\frac{\\pi}{2}, \\frac{\\pi}{2}[`.
	"""
	low = length / 2 if center else 0
	return (np.asarray(theta) + low) % length - low


# --------------------------------------------------
def manage_theta(theta: np.ndarray | pd.Series | float | list) -> np.ndarray:
	"""
	Contraint des angles en radians dans l'intervalle :math:`[-\\frac{\\pi}{2}, \\frac{\\pi}{2}[` (:func:`wrap_angle`).
	Puis passe des radians aux degrés pour faciliter la lisibilité.

	:param theta: Angles en radians.
	:return: Theta dans l'intervalle :math:`[-\\frac{\\pi}{2}, \\frac{\\pi}{2}[`.
	"""
	theta = wrap_angle(theta)  # Normalisation de l'intervalle de Theta
	return radians_to_degrees(wrap_angle(theta))


# ==================================================
# endregion Gestion des angles
# ==================================================

# ==================================================
# region Analyse
# ==================================================
def get_meta(data: list | np.ndarray) -> pd.DataFrame:
	"""
	Créer le DataFrame pour les informations meta (dimensions du fichier et calibration).

	:param data: Liste des informations en entrée.
	:return: :class:`DataFrame <pandas.DataFrame>` contenant les métadonnées.
	:raises ValueError: Si le nombre d'éléments ne correspond au nombre attendu pour le fichier méta.
	"""
	columns, types = FILES_COLUMNS["Meta"]["columns"], FILES_COLUMNS["Meta"]["types"]

	arr = np.asarray(data).reshape(1, -1)  # .				 Aplatit vers (N,) puis force (1, N)
	if arr.shape[1] != len(columns):
		raise ValueError(f"Le nombre d'éléments ne correspond pas : {arr.shape[1]} reçus, {len(columns)} attendus.")

	res = pd.DataFrame(arr, columns=columns, dtype=float)  # Transformation en DataFrame
	apply_dataframe_type(res, types)  # .					 Conversion en entier nullable (préserve les NaN si présents)
	return res


# --------------------------------------------------
def parse_irregular_array(data: np.ndarray) -> pd.DataFrame:
	"""
	Parsing du résultat de la DLL PALM.

	Entrée : un tableau 1D où chaque bloc est encodé comme : [L, x0, x1, ..., x{L-1}, L2, y0, y1, ..., ...]
	Le parsing s'arrête dès qu'un L ≤ 0 est rencontré.

	Règles :
		- Le premier élément d'un bloc (L) donne le nombre d'éléments qui suivent pour ce bloc.
		- Les longueurs négatives ou nulles (L ≤ 0) signalent la fin du flux.
		- Les blocs tronqués (pas assez d'éléments après L) lèvent une ``ValueError``.
		- Les valeurs des blocs (sans L) sont retournées dans le DataFrame.
		- Les lignes n'ayant pas le même nombre de colonnes sont complétées par NaN.

	:param data: Données 1D récupérées depuis la DLL PALM. Doit être indexable et de dimension 1.
	:return: :class:`DataFrame <pandas.DataFrame>` où chaque ligne correspond à un bloc et les colonnes contiennent les valeurs du bloc, complétées par NaN.
	:raise ValueError: Entrée invalide (nombre de dimensions ou taille finale incorrecte).
	"""
	if data.ndim != 1:
		raise ValueError("`data` doit être un tableau 1D.")

	rows: list[np.ndarray] = []
	i = 0
	n = data.size

	while i < n:
		# Lecture de L (la longueur annoncée du bloc)
		l_raw = data[i]
		try: length = int(l_raw)
		except (TypeError, ValueError): raise ValueError(f"Longueur de bloc non entière à l'indice {i}: {l_raw!r}") from None

		if length <= 0: break  # Fin du flux.

		i += 1  # On avance sur le premier élément du bloc.
		if i + length > n:
			raise ValueError(f"Bloc tronqué: longueur {length} annoncée à l'indice {i - 1}, mais seulement {n - i} élément(s) disponible(s).")
		# Extraction du bloc (les L valeurs, sans L lui-même).
		rows.append(np.asarray(data[i:i + length]))
		i += length  # Passer au bloc suivant.

	# Construction du DataFrame avec remplissage par NaN
	if not rows: return pd.DataFrame()  # Aucun bloc valide avant un L<=0 ou tableau vide

	max_len = max(len(r) for r in rows)
	out: np.ndarray = np.full((len(rows), max_len), np.nan, dtype=float)
	for r_idx, r in enumerate(rows):
		if r.size: out[r_idx, :r.size] = r

	columns = [f"Val_{k}" for k in range(max_len)]
	df = pd.DataFrame(out, columns=columns)
	return df


# --------------------------------------------------
def parse_result(data: np.ndarray, file_type: str = "Localization", fit_mode: int = 0) -> pd.DataFrame:
	"""
	Parsing du résultat de la DLL PALM.

	Pour les localisations et les trajectoires, on a un tableau 1D de grande taille en entrée :
		- On le découpe en tableau 2D à 13 colonnes (``N_SEGMENTS``). La taille du tableau est vérifiée et tronquée si nécessaire.
		- On le transforme en DataFrame avec les colonnes définies par ``SEGMENTS``.
		- On supprime les lignes remplies de 0 et de -1. Un test sur les colonnes X ou Y strictement positif suffit (le SigmaX et SigmaY peuvent être à 0).

	Pour les analyses des trajectoires, on a un tableau 1D représentant un tableau 2D irrégulier
	(avec un nombre de colonnes non constant (:func:`parse_irregular_array`).

	:param data: Données en entrée récupérées depuis la DLL PALM.
	:param file_type: Type de fichier à parser (Localization, Tracking, Astigmatism 3D Model, MSD, Instant diffusion, Fit).
	:param fit_mode: Mode d'ajustement (si nécessaire, pour les analyses des trajectoires).
	:return: :class:`DataFrame <pandas.DataFrame>` parsé.
	"""
	# Récupération des éléments
	if file_type not in FILES_COLUMNS:
		raise ValueError("file_type incorrect.")
	columns, types = FILES_COLUMNS[file_type]["columns"], FILES_COLUMNS[file_type]["types"]
	n_columns = len(columns)

	if file_type == "Localization" or file_type == "Tracking":
		# Manipulation du tableau 1D.
		size = (data.size // n_columns) * n_columns  # .					Récupération de la taille correcte si non multiple de N_SEGMENT
		data = data[:size].reshape(-1, n_columns)  # .						Passage en tableau 2D
		data = data[data[:, columns.index("X")] > 0]  # .					Filtrage sur les X inférieurs ou égal à 0 en amont.
		res = pd.DataFrame(data, columns=columns)  # .						Transformation en DataFrame
	elif file_type == "Astigmatism 3D Model":
		res = pd.DataFrame(data, columns=columns, index=MODEL_ROWS)
	else:  # .																Fichiers MSD, diffusion instantanée et ajustement du MSD.
		res = parse_irregular_array(data)
		res[(res > 0) & (res < TRACK_ANALYSIS_MIN)] = TRACK_ANALYSIS_MIN  # Ramène les petites valeurs positives au minimum autorisé (en conservant les -1).
		ncols = res.shape[1]
		if ncols == 0: return pd.DataFrame()
		if file_type == "MSD" or file_type == "Instant Diffusion": res.columns = [columns[0]] + [f"{columns[1]} {i}" for i in range(1, ncols)]
		else:
			# Les colonnes dépendent de l'ajustement.
			if not 1 <= fit_mode <= 3:
				raise ValueError(f"fit_mode doit être entre 1 et 3 : reçu {fit_mode}.")
			res.columns = columns + FILES_COLUMNS[f"Fit_{fit_mode}"]["columns"]

	apply_dataframe_type(res, types)
	return res


# --------------------------------------------------
def parse_track_analysis(msd: np.ndarray, instant_d: np.ndarray, instant_v: np.ndarray, fits: np.ndarray) -> dict[str, pd.DataFrame]:
	"""
	Décode les quatre tableaux de la nouvelle API en conservant les valeurs brutes.

	:param msd: Déplacements quadratiques moyens par écart de plans, en µm².
	:param instant_d: Diffusion par fenêtre, en µm²/s.
	:param instant_v: Vitesse nette par fenêtre, en µm/s.
	:param fits: Métadonnées et paramètres des quatre ajustements par trajectoire.
	:return: Résultats indexés par clé de tableau.
	"""
	result = {}
	for key, buffer in (("MSD", msd), ("InD", instant_d), ("InV", instant_v)):
		prefix, unit = TRACK_SERIES_COLUMNS[key]
		data = parse_irregular_array(buffer)
		if data.empty: data = pd.DataFrame(columns=["Track"])
		else: data.columns = ["Track"] + [f"{prefix} {i} ({unit})" for i in range(1, data.shape[1])]
		apply_dataframe_type(data, ["Track"], "int64")
		result[key] = data
	fit = parse_irregular_array(fits)
	if fit.empty: fit = pd.DataFrame(columns=TRACK_FIT_COLUMNS)
	else: fit.columns = TRACK_FIT_COLUMNS
	apply_dataframe_type(fit, ["Track", "Length"], "int64")
	result["Fit"] = fit
	return result


# --------------------------------------------------
def track_series_columns(data: pd.DataFrame, key: str) -> dict[int, str]:
	"""
	Repère les colonnes d'une série par numéro d'écart ou de fenêtre et unité.

	:param data: Tableau d'analyse exporté ou relu.
	:param key: Clé du tableau d'analyse, MSD, InD ou InV.
	:return: Noms des colonnes par numéro d'écart ou de fenêtre.
	"""
	prefix, unit = TRACK_SERIES_COLUMNS[key]
	columns = {}
	for column in data.columns:
		parts = str(column).split(maxsplit=2)
		if len(parts) == 3 and parts[0] == prefix and parts[2] == f"({unit})" and parts[1].isdecimal() and int(parts[1]) > 0:
			columns[int(parts[1])] = column
	return columns


# --------------------------------------------------
def track_durations(data: pd.DataFrame) -> pd.Series:
	"""
	Calcule la durée de chaque trajectoire du premier au dernier plan inclus, interruptions comprises.

	:param data: Tableau de trajectoires contenant les colonnes ``Track`` et ``Plane``.
	:return: Durées en plans indexées par identifiant de trajectoire, dans l'ordre de première apparition.
	"""
	bounds = data.groupby("Track", sort=False)["Plane"].agg(["min", "max"])
	return bounds["max"] - bounds["min"] + 1


# ==================================================
# endregion Analyse
# ==================================================
